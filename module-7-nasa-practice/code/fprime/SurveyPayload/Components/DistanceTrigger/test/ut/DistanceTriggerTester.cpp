// ======================================================================
// \title  DistanceTriggerTester.cpp
// \brief  Test harness for the DistanceTrigger component
// ======================================================================

#include "DistanceTriggerTester.hpp"

namespace SurveyPayload {

// Meters of northing per degree of latitude, matching the component's model
static constexpr F64 METERS_PER_DEG_LAT = 6371000.0 * 3.14159265358979323846 / 180.0;

constexpr F64 DistanceTriggerTester::START_LAT_DEG;
constexpr F64 DistanceTriggerTester::START_LON_DEG;
constexpr F32 DistanceTriggerTester::SURVEY_HEIGHT_M;

// ----------------------------------------------------------------------
// Construction and destruction
// ----------------------------------------------------------------------

DistanceTriggerTester ::DistanceTriggerTester()
    : DistanceTriggerGTestBase("DistanceTriggerTester", DistanceTriggerTester::MAX_HISTORY_SIZE),
      component("DistanceTrigger") {
    this->initComponents();
    this->connectPorts();
}

DistanceTriggerTester ::~DistanceTriggerTester() {
    this->component.deinit();
}

// ----------------------------------------------------------------------
// Helpers
// ----------------------------------------------------------------------

void DistanceTriggerTester ::setTriggerDistance(F32 meters) {
    this->paramSet_TRIGGER_DISTANCE(meters, Fw::ParamValid::VALID);
    this->component.loadParameters();
}

U32 DistanceTriggerTester ::lastPositionAge() const {
    return this->tlmHistory_LastPositionAge->at(this->tlmHistory_LastPositionAge->size() - 1).arg;
}

void DistanceTriggerTester ::sendFixNorth(F64 northM) {
    this->invoke_to_positionIn(0, START_LAT_DEG + northM / METERS_PER_DEG_LAT, START_LON_DEG, SURVEY_HEIGHT_M);
}

// ----------------------------------------------------------------------
// Tests
// ----------------------------------------------------------------------

void DistanceTriggerTester ::testGroundDistance() {
    // 0.001 degrees of latitude is 111.19 m on a 6371 km sphere
    ASSERT_NEAR(111.19, DistanceTrigger::groundDistanceM(42.0, -71.0, 42.001, -71.0), 0.01);
    // 0.001 degrees of longitude at 60 degrees north is half that
    ASSERT_NEAR(55.60, DistanceTrigger::groundDistanceM(60.0, 10.0, 60.0, 10.001), 0.01);
    // Same point
    ASSERT_NEAR(0.0, DistanceTrigger::groundDistanceM(42.0, -71.0, 42.0, -71.0), 1e-9);
}

void DistanceTriggerTester ::testIdleUntilStarted() {
    this->setTriggerDistance(10.0F);
    for (U32 i = 0; i < 50; i++) {
        this->sendFixNorth(static_cast<F64>(i));
    }
    ASSERT_from_photoRequestOut_SIZE(0);
    ASSERT_EVENTS_SIZE(0);
}

void DistanceTriggerTester ::testPhotosAlongTransect() {
    this->setTriggerDistance(10.0F);
    this->sendCmd_START_SURVEY(0, 1);
    ASSERT_CMD_RESPONSE_SIZE(1);
    ASSERT_CMD_RESPONSE(0, DistanceTrigger::OPCODE_START_SURVEY, 1, Fw::CmdResponse::OK);
    ASSERT_EVENTS_SurveyStarted_SIZE(1);
    ASSERT_EVENTS_SurveyStarted(0, 10.0F);

    // Fixes at 0.0, then 1.5, 2.5, ... 100.5 m north. The half meter keeps
    // the comparison away from floating point ties at exactly 10 m.
    for (U32 i = 0; i <= 100; i++) {
        this->sendFixNorth(static_cast<F64>(i) + (i == 0 ? 0.0 : 0.5));
    }
    // Photo 1 at the first fix, then at 10.5, 20.5, ... 100.5 m: 1 + 10 = 11
    ASSERT_from_photoRequestOut_SIZE(11);
    ASSERT_EVENTS_PhotoRequested_SIZE(11);
    ASSERT_EQ(11U, this->tlmHistory_PhotoCount->at(this->tlmHistory_PhotoCount->size() - 1).arg);
    // Sequence numbers start at 1 and carry the survey height
    ASSERT_EQ(1U, this->fromPortHistory_photoRequestOut->at(0).sequence);
    ASSERT_EQ(11U, this->fromPortHistory_photoRequestOut->at(10).sequence);
    ASSERT_EQ(SURVEY_HEIGHT_M, this->fromPortHistory_photoRequestOut->at(10).heightM);
    // The second photo was requested 10.5 m from the first
    ASSERT_NEAR(10.5, this->eventHistory_PhotoRequested->at(1).distanceM, 0.01);
}

void DistanceTriggerTester ::testParameterChangesSpacing() {
    this->setTriggerDistance(25.0F);
    this->sendCmd_START_SURVEY(0, 1);
    for (U32 i = 0; i <= 100; i++) {
        this->sendFixNorth(static_cast<F64>(i) + (i == 0 ? 0.0 : 0.5));
    }
    // Photo 1 at the first fix, then at 25.5, 50.5, 75.5 and 100.5 m: 5
    ASSERT_from_photoRequestOut_SIZE(5);
}

void DistanceTriggerTester ::testInvalidParameterFallsBack() {
    this->setTriggerDistance(0.0F);
    this->sendCmd_START_SURVEY(0, 1);
    ASSERT_EVENTS_TriggerDistanceInvalid_SIZE(1);
    ASSERT_EVENTS_SurveyStarted(0, DistanceTrigger::DEFAULT_TRIGGER_DISTANCE_M);
}

void DistanceTriggerTester ::testPositionLostAndRegained() {
    this->setTriggerDistance(10.0F);
    this->sendCmd_START_SURVEY(0, 1);
    this->sendFixNorth(0.0);

    // Three quiet seconds are allowed
    for (U32 i = 0; i < DistanceTrigger::POSITION_TIMEOUT_S; i++) {
        this->invoke_to_schedIn(0, 0);
    }
    ASSERT_EVENTS_PositionLost_SIZE(0);
    ASSERT_EQ(DistanceTrigger::POSITION_TIMEOUT_S, this->lastPositionAge());

    // The fourth is reported, and only once
    this->invoke_to_schedIn(0, 0);
    this->invoke_to_schedIn(0, 0);
    ASSERT_EVENTS_PositionLost_SIZE(1);
    ASSERT_EVENTS_PositionLost(0, DistanceTrigger::POSITION_TIMEOUT_S + 1);

    // The next fix clears it
    this->sendFixNorth(1.0);
    ASSERT_EVENTS_PositionRegained_SIZE(1);
    this->invoke_to_schedIn(0, 0);
    ASSERT_EQ(1U, this->lastPositionAge());
    ASSERT_EVENTS_PositionLost_SIZE(1);
}

void DistanceTriggerTester ::testStopSurvey() {
    this->setTriggerDistance(10.0F);
    this->sendCmd_START_SURVEY(0, 1);
    this->sendFixNorth(0.0);
    this->sendFixNorth(10.5);
    this->sendCmd_STOP_SURVEY(0, 2);
    ASSERT_EVENTS_SurveyStopped_SIZE(1);
    ASSERT_EVENTS_SurveyStopped(0, 2);
    this->sendFixNorth(40.0);
    ASSERT_from_photoRequestOut_SIZE(2);

    // No position lost reports once the survey is stopped
    for (U32 i = 0; i < 10; i++) {
        this->invoke_to_schedIn(0, 0);
    }
    ASSERT_EVENTS_PositionLost_SIZE(0);
}

// TODO(learner): add testMinHeightGate. See the code README, "Your part".

}  // namespace SurveyPayload

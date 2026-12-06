// ======================================================================
// \title  DistanceTrigger.cpp
// \brief  Requests a photo each time the aircraft has moved the trigger
//         distance over the ground, and reports when position is lost.
// ======================================================================

#include "SurveyPayload/Components/DistanceTrigger/DistanceTrigger.hpp"

#include <cmath>
#include <limits>

namespace SurveyPayload {

// Definitions for the class constants. F Prime builds as C++14, where a
// static constexpr member that is passed by reference needs one.
constexpr U32 DistanceTrigger::POSITION_TIMEOUT_S;
constexpr F32 DistanceTrigger::DEFAULT_TRIGGER_DISTANCE_M;

// ----------------------------------------------------------------------
// Component construction and destruction
// ----------------------------------------------------------------------

DistanceTrigger ::DistanceTrigger(const char* const compName)
    : DistanceTriggerComponentBase(compName),
      m_active(false),
      m_haveAnchor(false),
      m_positionLost(false),
      m_anchorLatDeg(0.0),
      m_anchorLonDeg(0.0),
      m_photoCount(0),
      m_positionAgeS(0) {}

DistanceTrigger ::~DistanceTrigger() {}

// ----------------------------------------------------------------------
// Geometry
// ----------------------------------------------------------------------

F64 DistanceTrigger ::groundDistanceM(F64 lat1Deg, F64 lon1Deg, F64 lat2Deg, F64 lon2Deg) {
    // One degree of latitude is the same length everywhere. One degree of
    // longitude shrinks with the cosine of the latitude.
    static constexpr F64 EARTH_RADIUS_M = 6371000.0;
    static constexpr F64 DEG_TO_RAD = 3.14159265358979323846 / 180.0;
    const F64 meanLatRad = 0.5 * (lat1Deg + lat2Deg) * DEG_TO_RAD;
    const F64 northM = (lat2Deg - lat1Deg) * DEG_TO_RAD * EARTH_RADIUS_M;
    const F64 eastM = (lon2Deg - lon1Deg) * DEG_TO_RAD * EARTH_RADIUS_M * std::cos(meanLatRad);
    return std::sqrt(northM * northM + eastM * eastM);
}

// ----------------------------------------------------------------------
// Handler implementations for typed input ports
// ----------------------------------------------------------------------

void DistanceTrigger ::positionIn_handler(FwIndexType portNum, F64 latitudeDeg, F64 longitudeDeg, F32 heightM) {
    this->m_positionAgeS = 0;
    if (this->m_positionLost) {
        this->m_positionLost = false;
        this->log_ACTIVITY_HI_PositionRegained();
    }
    if (!this->m_active) {
        return;
    }

    // TODO(learner): skip the photo and send PhotoSkippedLow when heightM is
    // below the MIN_HEIGHT parameter. See the code README, "Your part".

    if (!this->m_haveAnchor) {
        // First fix of the survey: photo 1, distance 0
        this->requestPhoto(latitudeDeg, longitudeDeg, heightM, 0.0F);
        return;
    }
    const F32 distanceM = static_cast<F32>(
        groundDistanceM(this->m_anchorLatDeg, this->m_anchorLonDeg, latitudeDeg, longitudeDeg));
    if (distanceM >= this->triggerDistanceM()) {
        this->requestPhoto(latitudeDeg, longitudeDeg, heightM, distanceM);
    } else {
        this->tlmWrite_DistanceSinceLastPhoto(distanceM);
    }
}

void DistanceTrigger ::schedIn_handler(FwIndexType portNum, U32 context) {
    if (this->m_positionAgeS < std::numeric_limits<U32>::max()) {
        this->m_positionAgeS++;
    }
    this->tlmWrite_LastPositionAge(this->m_positionAgeS);
    if (this->m_active && !this->m_positionLost && this->m_positionAgeS > POSITION_TIMEOUT_S) {
        this->m_positionLost = true;
        this->log_WARNING_HI_PositionLost(this->m_positionAgeS);
    }
}

// ----------------------------------------------------------------------
// Handler implementations for commands
// ----------------------------------------------------------------------

void DistanceTrigger ::START_SURVEY_cmdHandler(FwOpcodeType opCode, U32 cmdSeq) {
    this->m_active = true;
    this->m_haveAnchor = false;
    this->m_positionLost = false;
    this->m_photoCount = 0;
    this->tlmWrite_PhotoCount(this->m_photoCount);
    this->log_ACTIVITY_HI_SurveyStarted(this->triggerDistanceM());
    this->cmdResponse_out(opCode, cmdSeq, Fw::CmdResponse::OK);
}

void DistanceTrigger ::STOP_SURVEY_cmdHandler(FwOpcodeType opCode, U32 cmdSeq) {
    this->m_active = false;
    this->log_ACTIVITY_HI_SurveyStopped(this->m_photoCount);
    this->cmdResponse_out(opCode, cmdSeq, Fw::CmdResponse::OK);
}

// ----------------------------------------------------------------------
// Helpers
// ----------------------------------------------------------------------

F32 DistanceTrigger ::triggerDistanceM() {
    Fw::ParamValid valid;
    const F32 value = this->paramGet_TRIGGER_DISTANCE(valid);
    if (valid == Fw::ParamValid::INVALID || valid == Fw::ParamValid::UNINIT) {
        return DEFAULT_TRIGGER_DISTANCE_M;
    }
    if (!(value > 0.0F)) {
        this->log_WARNING_LO_TriggerDistanceInvalid(value);
        return DEFAULT_TRIGGER_DISTANCE_M;
    }
    return value;
}

void DistanceTrigger ::requestPhoto(F64 latitudeDeg, F64 longitudeDeg, F32 heightM, F32 distanceM) {
    this->m_haveAnchor = true;
    this->m_anchorLatDeg = latitudeDeg;
    this->m_anchorLonDeg = longitudeDeg;
    this->m_photoCount++;
    if (this->isConnected_photoRequestOut_OutputPort(0)) {
        this->photoRequestOut_out(0, this->m_photoCount, latitudeDeg, longitudeDeg, heightM);
    }
    this->log_ACTIVITY_LO_PhotoRequested(this->m_photoCount, distanceM);
    this->tlmWrite_PhotoCount(this->m_photoCount);
    this->tlmWrite_DistanceSinceLastPhoto(0.0F);
}

}  // namespace SurveyPayload

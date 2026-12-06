// ======================================================================
// \title  DistanceTriggerTestMain.cpp
// \brief  Test main for the DistanceTrigger component
// ======================================================================

#include "DistanceTriggerTester.hpp"

TEST(Geometry, GroundDistance) {
    SurveyPayload::DistanceTriggerTester tester;
    tester.testGroundDistance();
}

TEST(Survey, IdleUntilStarted) {
    SurveyPayload::DistanceTriggerTester tester;
    tester.testIdleUntilStarted();
}

TEST(Survey, PhotosAlongTransect) {
    SurveyPayload::DistanceTriggerTester tester;
    tester.testPhotosAlongTransect();
}

TEST(Survey, ParameterChangesSpacing) {
    SurveyPayload::DistanceTriggerTester tester;
    tester.testParameterChangesSpacing();
}

TEST(Survey, InvalidParameterFallsBack) {
    SurveyPayload::DistanceTriggerTester tester;
    tester.testInvalidParameterFallsBack();
}

TEST(Position, LostAndRegained) {
    SurveyPayload::DistanceTriggerTester tester;
    tester.testPositionLostAndRegained();
}

TEST(Survey, StopSurvey) {
    SurveyPayload::DistanceTriggerTester tester;
    tester.testStopSurvey();
}

int main(int argc, char** argv) {
    ::testing::InitGoogleTest(&argc, argv);
    return RUN_ALL_TESTS();
}

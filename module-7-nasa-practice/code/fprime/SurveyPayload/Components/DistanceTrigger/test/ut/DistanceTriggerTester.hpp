// ======================================================================
// \title  DistanceTriggerTester.hpp
// \brief  Test harness for the DistanceTrigger component
// ======================================================================

#ifndef SurveyPayload_DistanceTriggerTester_HPP
#define SurveyPayload_DistanceTriggerTester_HPP

#include "SurveyPayload/Components/DistanceTrigger/DistanceTrigger.hpp"
#include "SurveyPayload/Components/DistanceTrigger/DistanceTriggerGTestBase.hpp"

namespace SurveyPayload {

class DistanceTriggerTester final : public DistanceTriggerGTestBase {
  public:
    // Maximum size of histories storing events, telemetry, and port outputs
    static const FwSizeType MAX_HISTORY_SIZE = 500;

    // Instance ID supplied to the component instance under test
    static const FwEnumStoreType TEST_INSTANCE_ID = 0;

    // A point on the ground to start test tracks from (not a real site)
    static constexpr F64 START_LAT_DEG = 42.0;
    static constexpr F64 START_LON_DEG = -71.0;

    // Survey height from MR-3
    static constexpr F32 SURVEY_HEIGHT_M = 60.0F;

  public:
    //! Construct object DistanceTriggerTester
    DistanceTriggerTester();

    //! Destroy object DistanceTriggerTester
    ~DistanceTriggerTester();

  public:
    // ----------------------------------------------------------------------
    // Tests
    // ----------------------------------------------------------------------

    //! The distance helper agrees with hand arithmetic
    void testGroundDistance();

    //! No photo requests before START_SURVEY
    void testIdleUntilStarted();

    //! A 100 m straight line at 1 m per fix gives the expected photo count
    void testPhotosAlongTransect();

    //! Changing the parameter changes the spacing
    void testParameterChangesSpacing();

    //! A zero trigger distance is rejected and the default is used
    void testInvalidParameterFallsBack();

    //! Position lost is reported once, then regained
    void testPositionLostAndRegained();

    //! STOP_SURVEY stops the requests and reports the count
    void testStopSurvey();

  private:
    // ----------------------------------------------------------------------
    // Helper functions
    // ----------------------------------------------------------------------

    //! Connect ports
    void connectPorts();

    //! Initialize components
    void initComponents();

    //! Set the trigger distance parameter as if loaded from the database
    void setTriggerDistance(F32 meters);

    //! Send one fix that is northM meters north of the start point
    void sendFixNorth(F64 northM);

    //! The newest value of the LastPositionAge telemetry channel
    U32 lastPositionAge() const;

  private:
    //! The component under test
    DistanceTrigger component;
};

}  // namespace SurveyPayload

#endif

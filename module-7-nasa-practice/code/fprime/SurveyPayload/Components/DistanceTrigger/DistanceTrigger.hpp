// ======================================================================
// \title  DistanceTrigger.hpp
// \brief  Requests a photo each time the aircraft has moved the trigger
//         distance over the ground, and reports when position is lost.
// ======================================================================

#ifndef SurveyPayload_DistanceTrigger_HPP
#define SurveyPayload_DistanceTrigger_HPP

#include "SurveyPayload/Components/DistanceTrigger/DistanceTriggerComponentAc.hpp"

namespace SurveyPayload {

class DistanceTrigger final : public DistanceTriggerComponentBase {
    // The unit test harness reads the private state
    friend class DistanceTriggerTester;

  public:
    //! Seconds without a fix, during a survey, before PositionLost is sent
    static constexpr U32 POSITION_TIMEOUT_S = 3;

    //! Trigger distance used when the parameter is missing or not positive
    static constexpr F32 DEFAULT_TRIGGER_DISTANCE_M = 11.5F;

    //! Construct DistanceTrigger object
    DistanceTrigger(const char* const compName  //!< The component name
    );

    //! Destroy DistanceTrigger object
    ~DistanceTrigger();

    //! Ground distance in meters between two positions given in degrees.
    //! Flat-earth approximation: good to well under 1% over a 6 hectare site.
    static F64 groundDistanceM(F64 lat1Deg, F64 lon1Deg, F64 lat2Deg, F64 lon2Deg);

  private:
    // ----------------------------------------------------------------------
    // Handler implementations for typed input ports
    // ----------------------------------------------------------------------

    //! Position fixes from the position source
    void positionIn_handler(FwIndexType portNum,  //!< The port number
                            F64 latitudeDeg,      //!< Latitude in degrees, north positive
                            F64 longitudeDeg,     //!< Longitude in degrees, east positive
                            F32 heightM           //!< Height above the takeoff point in meters
                            ) override;

    //! 1 Hz tick from a rate group. Drives the position age count.
    void schedIn_handler(FwIndexType portNum,  //!< The port number
                         U32 context           //!< The call order
                         ) override;

    // ----------------------------------------------------------------------
    // Handler implementations for commands
    // ----------------------------------------------------------------------

    //! Start requesting photos. The first fix after this command gets photo 1.
    void START_SURVEY_cmdHandler(FwOpcodeType opCode,  //!< The opcode
                                 U32 cmdSeq            //!< The command sequence number
                                 ) override;

    //! Stop requesting photos
    void STOP_SURVEY_cmdHandler(FwOpcodeType opCode,  //!< The opcode
                                U32 cmdSeq            //!< The command sequence number
                                ) override;

    // ----------------------------------------------------------------------
    // Helpers
    // ----------------------------------------------------------------------

    //! Read the trigger distance parameter. Falls back to the default and
    //! sends TriggerDistanceInvalid if the value is zero or negative.
    F32 triggerDistanceM();

    //! Send one photo request and make this fix the new anchor
    void requestPhoto(F64 latitudeDeg, F64 longitudeDeg, F32 heightM, F32 distanceM);

    // ----------------------------------------------------------------------
    // State
    // ----------------------------------------------------------------------

    bool m_active;        //!< True between START_SURVEY and STOP_SURVEY
    bool m_haveAnchor;    //!< True once this survey has requested a photo
    bool m_positionLost;  //!< True after PositionLost, until the next fix
    F64 m_anchorLatDeg;   //!< Latitude of the last photo request
    F64 m_anchorLonDeg;   //!< Longitude of the last photo request
    U32 m_photoCount;     //!< Photos requested in this survey
    U32 m_positionAgeS;   //!< Ticks (seconds) since the last fix
};

}  // namespace SurveyPayload

#endif

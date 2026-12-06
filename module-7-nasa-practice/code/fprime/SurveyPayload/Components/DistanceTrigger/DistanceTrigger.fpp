module SurveyPayload {

  @ Requests one photo each time the aircraft has moved TRIGGER_DISTANCE
  @ meters over the ground since the last photo. Also watches the age of the
  @ last position fix and reports when position is lost.
  passive component DistanceTrigger {

    # ----------------------------------------------------------------------
    # Ports
    # ----------------------------------------------------------------------

    @ Position fixes from the position source
    guarded input port positionIn: PositionFix

    @ 1 Hz tick from a rate group. Drives the position age count.
    guarded input port schedIn: Svc.Sched

    @ Photo requests to the camera manager and the log writer
    output port photoRequestOut: PhotoRequest

    # ----------------------------------------------------------------------
    # Commands
    # ----------------------------------------------------------------------

    @ Start requesting photos. The first fix after this command gets photo 1.
    guarded command START_SURVEY

    @ Stop requesting photos
    guarded command STOP_SURVEY

    # ----------------------------------------------------------------------
    # Parameters
    # ----------------------------------------------------------------------

    @ Ground distance between photos, in meters.
    @ The default is a quarter of the 46 m along-track footprint at 60 m.
    @ Replace it with the number you worked out in Module 2 Lesson 4.
    @ The autocoder adds the commands TRIGGER_DISTANCE_PRM_SET and
    @ TRIGGER_DISTANCE_PRM_SAVE. They are the "set trigger distance" command.
    param TRIGGER_DISTANCE: F32 default 11.5

    # TODO(learner): add a MIN_HEIGHT parameter (F32, meters, default 0.0)
    # and a PhotoSkippedLow event. See the code README, "Your part".

    # ----------------------------------------------------------------------
    # Events
    # ----------------------------------------------------------------------

    @ Survey started
    event SurveyStarted(
      triggerDistanceM: F32 @< Trigger distance in use
    ) severity activity high format "Survey started, photo every {.1f} m"

    @ Survey stopped
    event SurveyStopped(
      photoCount: U32 @< Photos requested in this survey
    ) severity activity high format "Survey stopped after {} photo requests"

    @ A photo was requested
    event PhotoRequested(
      sequence: U32 @< Photo number
      distanceM: F32 @< Ground distance since the last photo
    ) severity activity low format "Photo {} requested after {.1f} m"

    @ No position fix has arrived for too long during a survey
    event PositionLost(
      ageS: U32 @< Seconds since the last fix
    ) severity warning high format "Position lost, last fix {} s ago"

    @ Position fixes are arriving again
    event PositionRegained severity activity high format "Position regained"

    @ The trigger distance parameter is not usable, so the default is in use
    event TriggerDistanceInvalid(
      valueM: F32 @< The rejected value
    ) severity warning low format "Trigger distance {.1f} m rejected, using default"

    # ----------------------------------------------------------------------
    # Telemetry
    # ----------------------------------------------------------------------

    @ Photos requested in this survey
    telemetry PhotoCount: U32

    @ Seconds since the last position fix
    telemetry LastPositionAge: U32

    @ Ground distance since the last photo, in meters
    telemetry DistanceSinceLastPhoto: F32 format "{.1f}"

    # ----------------------------------------------------------------------
    # Standard ports for commands, events, telemetry and parameters
    # ----------------------------------------------------------------------

    time get port timeCaller
    command reg port cmdRegOut
    command recv port cmdIn
    command resp port cmdResponseOut
    text event port logTextOut
    event port logOut
    telemetry port tlmOut
    param get port prmGetOut
    param set port prmSetOut

  }

}

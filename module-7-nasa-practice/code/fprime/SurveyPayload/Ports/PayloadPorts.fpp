module SurveyPayload {

  @ One position report from the autopilot.
  @ Filled from the MAVLink GLOBAL_POSITION_INT message by the position source.
  port PositionFix(
    latitudeDeg: F64 @< Latitude in degrees, north positive
    longitudeDeg: F64 @< Longitude in degrees, east positive
    heightM: F32 @< Height above the takeoff point in meters
  )

  @ A request to take one photo, with the position that caused it.
  @ The camera manager acts on it. The log writer records it.
  port PhotoRequest(
    sequence: U32 @< Photo number in this survey, starting at 1
    latitudeDeg: F64 @< Latitude of the fix that triggered the photo
    longitudeDeg: F64 @< Longitude of the fix that triggered the photo
    heightM: F32 @< Height of the fix that triggered the photo
  )

}

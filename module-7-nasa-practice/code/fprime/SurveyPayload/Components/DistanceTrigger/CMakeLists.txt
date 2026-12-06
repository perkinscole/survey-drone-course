# DistanceTrigger: asks for a photo each time the aircraft has moved the
# trigger distance over the ground.

register_fprime_module(
  AUTOCODER_INPUTS
    "${CMAKE_CURRENT_LIST_DIR}/DistanceTrigger.fpp"
  SOURCES
    "${CMAKE_CURRENT_LIST_DIR}/DistanceTrigger.cpp"
  HEADERS
    "${CMAKE_CURRENT_LIST_DIR}/DistanceTrigger.hpp"
  DEPENDS
    SurveyPayload_Ports
)

register_fprime_ut(
  AUTOCODER_INPUTS
    "${CMAKE_CURRENT_LIST_DIR}/DistanceTrigger.fpp"
  SOURCES
    "${CMAKE_CURRENT_LIST_DIR}/test/ut/DistanceTriggerTester.cpp"
    "${CMAKE_CURRENT_LIST_DIR}/test/ut/DistanceTriggerTestMain.cpp"
  UT_AUTO_HELPERS
)

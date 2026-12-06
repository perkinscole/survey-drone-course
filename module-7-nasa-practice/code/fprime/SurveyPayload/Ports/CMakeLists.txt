# Port types shared by the payload components.
# A module with only FPP inputs: the autocoder writes the C++ port classes.

register_fprime_module(
  AUTOCODER_INPUTS
    "${CMAKE_CURRENT_LIST_DIR}/PayloadPorts.fpp"
)

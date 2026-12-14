bout_add_mms_test(
  MMS-spatial-advection
  SOURCES advection.cxx
  USE_RUNTEST USE_DATA_BOUT_INP
  REQUIRES BOUT_ENABLE_ALL_TESTS
  PROCESSORS 4
)

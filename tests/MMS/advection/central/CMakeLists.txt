bout_add_mms_test(
  MMS-advection-central
  USE_RUNTEST USE_DATA_BOUT_INP
  EXTRA_FILES parent.py
  EXTRA_DEPENDS MMS-advection
  REQUIRES BOUT_ENABLE_ALL_TESTS
  PROCESSORS 8
)

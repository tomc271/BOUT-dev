add_executable(MMS-advection advection.cxx)
bout_target_enable_hip(MMS-advection)
target_link_libraries(MMS-advection bout++)
set_target_properties(MMS-advection PROPERTIES FOLDER tests/MMS)
set_target_properties(MMS-advection PROPERTIES OUTPUT_NAME advection)
add_dependencies(build-check-mms-tests MMS-advection)
bout_copy_file(data/BOUT.inp)
bout_copy_file(test_advection.py)

# One ctest test per scheme, each running a single parametrised case, so
# ctest can still schedule the schemes in parallel
foreach(scheme IN ITEMS arakawa central upwind weno3)
  bout_add_mms_test(
    MMS-advection-${scheme}
    USE_RUNTEST
    PYTHON_TEST_FILE "test_advection.py::test_advection[${scheme}]"
    EXTRA_DEPENDS MMS-advection
    REQUIRES BOUT_RUN_ALL_TESTS
    PROCESSORS 8
  )
endforeach()

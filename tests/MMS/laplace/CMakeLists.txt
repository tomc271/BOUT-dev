bout_add_mms_test(
  MMS-laplace
  SOURCES laplace.cxx
  USE_RUNTEST USE_DATA_BOUT_INP
  REQUIRES BOUT_ENABLE_ALL_TESTS
  # With 3D metrics the default Laplacian is PETSc's unpreconditioned GMRES,
  # which doesn't converge at this test's larger grid sizes
  CONFLICTS BOUT_USE_METRIC_3D
  PROCESSORS 2
)

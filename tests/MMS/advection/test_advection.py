#!/usr/bin/env python3
#
# MMS test of the advection operators
#
# Runs each scheme at increasing resolution and checks that the error
# in f converges at the expected order

import numpy as np
import pytest
from boutdata.collect import collect
from boututils.run_wrapper import launch_safe, shell

NPROC = 8
NXLIST = [64, 128]

# Scheme name: (command-line options, expected order of convergence)
SCHEMES = {
    "arakawa": ("method=2", 2),
    "central": ("method=0 mesh:ddx:upwind=c2 mesh:ddz:upwind=c2", 2),
    "upwind": ("method=0 mesh:ddx:upwind=u1 mesh:ddz:upwind=u1", 1),
    "weno3": ("method=0 mesh:ddx:upwind=w3 mesh:ddz:upwind=w3", 3),
}


def run_case(nx: int, options: str) -> np.ndarray:
    """Run at resolution ``nx`` and return the MMS error in ``f``"""
    # Set the X and Z mesh size
    dx = 2.0 * np.pi / nx
    cmd = f"./advection {options} mesh:nx={nx + 4} mesh:dx={dx} MZ={nx}"
    print(f"Running command: {cmd}")

    # Delete old data
    shell("rm -f data/BOUT.dmp.*.nc")

    _, out = launch_safe(cmd, nproc=NPROC, pipe=True)

    # Save output to log file
    with open(f"run.log.{nx}", "w") as f:
        f.write(out)

    return collect("E_f", xguards=False, tind=[1, 1], info=False, path="data")


@pytest.mark.parametrize("scheme", SCHEMES.keys())
def test_advection(scheme):
    options, expected_order = SCHEMES[scheme]

    error_2 = []  # The L2 error (RMS)
    for nx in NXLIST:
        error = run_case(nx, options)
        error_2.append(np.sqrt(np.mean(error**2)))
        print(
            f"nx={nx}: l-2 error {error_2[-1]:.3e}, l-inf error {np.max(np.abs(error)):.3e}"
        )

    # Convergence order between the two finest resolutions
    dx = 1.0 / np.array(NXLIST)
    order = np.log(error_2[-1] / error_2[-2]) / np.log(dx[-1] / dx[-2])
    print(f"Convergence order = {order:f}")

    errors = ", ".join(f"nx={nx}: {err:.3e}" for nx, err in zip(NXLIST, error_2))
    assert expected_order - 0.25 < order < expected_order + 0.75, (
        f"Convergence order {order:.3f} too far from expected order {expected_order}"
        f" (l-2 errors {errors})"
    )

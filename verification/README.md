# Reproduce the finite checks

Run these commands from the repository root with Python 3.10 or newer.

    python -m pip install -r verification/requirements.txt
    OPENBLAS_NUM_THREADS=1 python verification/check_code.py
    OPENBLAS_NUM_THREADS=1 python verification/check_cadence.py

The code check tests the two tagged branch marginals for one through seven probes. It compares the entire error Gram matrix, projected drift, signal gap, and lost-mode syndrome coefficients with the closed forms. It also checks the collective-spin norm against direct matrix singular values. A seeded exponential-lifetime simulation validates the count compensator's moments for three initial excitation numbers.

The cadence check builds the finite-dimensional Lindblad evolution and recovery explicitly for up to three probes. It checks the logical generator and derivative error bounds in representative efficiency and recovery regimes. A successful run reports the number of tested combinations.

These are finite checks. The [code proof](../science/feedback-code.md), [counting bound](../science/counting-converse.md), and [efficiency and cadence proof](../science/efficiency-and-cadence.md) establish the stated models and limits.

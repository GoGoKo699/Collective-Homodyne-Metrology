"""Check the two tagged code branches, homodyne feedback drift and loss gauge."""

import math

import numpy as np
from scipy.linalg import null_space


def embed(operator, site, n):
    return np.kron(np.kron(np.eye(2**site), operator), np.eye(2**(n - site - 1)))


def tensor_power(state, n):
    result = np.ones(1, dtype=complex)
    for _ in range(n):
        result = np.kron(result, state)
    return result


def check_code(n):
    lower = np.array([[0, 1], [0, 0]], dtype=complex)
    lowerings = np.array([embed(lower, site, n) for site in range(n)])
    row = np.ones((1, n)) / math.sqrt(n)
    mixing = np.vstack((row, null_space(row).T))
    modes = np.einsum("ij,jab->iab", mixing, lowerings)
    collective = modes[0]
    quadrature = (collective + collective.conj().T) / 2
    feedback = (collective - collective.conj().T) / (2j)
    drift = (quadrature @ feedback + feedback @ quadrature) / 2
    number = sum(operator.conj().T @ operator for operator in lowerings)
    errors = [np.eye(2**n), quadrature, *modes[1:]]

    plus_y = tensor_power(np.array([1, 1j]) / math.sqrt(2), n)
    minus_y = tensor_power(np.array([1, -1j]) / math.sqrt(2), n)
    zero = tensor_power(np.array([1, 0]), n)
    one = tensor_power(np.array([0, 1]), n)
    branches = (((0.5, plus_y), (0.5, minus_y)), ((0.75, zero), (0.25, one)))

    def average(matrix, branch):
        return sum(weight * np.vdot(vector, matrix @ vector) for weight, vector in branch)

    for branch in branches:
        gram = [[average(left.conj().T @ right, branch) for right in errors] for left in errors]
        np.testing.assert_allclose(gram, np.diag([1, *([0.25] * n)]), atol=2e-12)
        np.testing.assert_allclose(average(drift, branch), 0, atol=2e-12)
    gap = average(number, branches[0]) - average(number, branches[1])
    np.testing.assert_allclose(gap, n / 4, atol=2e-12)
    cap = (n + 1) ** 2 // 4 / n
    np.testing.assert_allclose(np.linalg.norm(collective, 2) ** 2, cap, atol=2e-12)
    for branch, expected in zip(branches, [(0.5, math.sqrt(n) / 2), (0.25, math.sqrt(3) / 4)]):
        projected = average(quadrature @ collective, branch) / 0.5
        residual = math.sqrt(average(collective.conj().T @ collective, branch).real - abs(projected) ** 2)
        np.testing.assert_allclose([projected, residual], expected, atol=2e-12)
    print(f"n={n}  exact-code gap={gap.real:.6g}  spectral upper bound={cap:.6g}")


def check_count_compensator():
    rng = np.random.default_rng(1439)
    decay = 0.63
    duration = 0.81
    trajectories = 400_000
    for initial in [1, 4, 8]:
        lifetimes = rng.exponential(1 / decay, (trajectories, initial))
        counts = (lifetimes < duration).sum(axis=1)
        occupation = np.minimum(lifetimes, duration).sum(axis=1)
        tangent = occupation - counts / decay
        variance = initial * (-math.expm1(-decay * duration)) / decay**2
        assert abs(tangent.mean()) < 5 * math.sqrt(variance / trajectories)
        assert abs(np.mean(tangent**2) - variance) < 0.015 * variance
        print(f"m={initial}  compensated mean={tangent.mean():+.5g}  variance={np.mean(tangent**2):.6g}  target={variance:.6g}")


if __name__ == "__main__":
    for n in range(1, 8):
        check_code(n)
    check_count_compensator()

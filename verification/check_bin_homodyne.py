"""Finite checks for the endpoint homodyne instrument and hidden counts."""

import numpy as np
from scipy.linalg import expm, null_space


def vacuum_dilation_parameters(gamma, duration, frequency):
    probability = -np.expm1(-gamma * duration)
    rate = gamma + 1j * frequency
    amplitude = np.exp(-(gamma / 2 + 1j * frequency) * duration)
    mode_overlap = -gamma * np.expm1(-rate * duration) / (rate * probability)
    return probability, amplitude, mode_overlap


def exact_overlap(gamma, duration, frequency):
    probability, amplitude, mode_overlap = vacuum_dilation_parameters(
        gamma, duration, frequency
    )
    vacuum_displacement = np.exp(-probability / 8)
    return vacuum_displacement * (
        (3 + amplitude.conjugate()) / 4
        * ((1 + amplitude) / 2 + probability * mode_overlap / 4)
        + probability * (amplitude - 1) * mode_overlap.conjugate() / 8
        + probability / 4 * (1 - probability * abs(mode_overlap) ** 2 / 4)
    )


def branch_states(gamma, duration, frequency, fock_size):
    """Propagate the two physical site states and apply their decoding maps."""
    probability, amplitude, mode_overlap = vacuum_dilation_parameters(
        gamma, duration, frequency
    )
    site_basis = np.eye(4, dtype=complex)
    zero_zero, zero_one, one_zero, one_one = site_basis.T
    plus_y = (zero_zero + 1j * one_zero) / np.sqrt(2)
    error_y = (1j * zero_zero + one_zero) / np.sqrt(2)
    purified = (np.sqrt(3) * zero_zero + one_one) / 2
    purified_orthogonal = (zero_zero - np.sqrt(3) * one_one) / 2
    decoder_a = np.stack([plus_y, error_y, zero_one, one_one]).conj()
    decoder_b = np.stack([purified, zero_one, purified_orthogonal, one_zero]).conj()

    survival = np.diag([1, 1, amplitude, amplitude])
    lowering = np.outer(zero_zero, one_zero) + np.outer(zero_one, one_one)
    vacuum = np.zeros((fock_size, 2), dtype=complex)
    vacuum[0, 0] = 1
    photon = np.zeros_like(vacuum)
    photon[1, 0] = mode_overlap
    photon[0, 1] = np.sqrt(max(0, 1 - abs(mode_overlap) ** 2))

    def decoded(state, unitary):
        evolved = np.einsum("a,bc->abc", survival @ state, vacuum)
        evolved += np.sqrt(probability) * np.einsum("a,bc->abc", lowering @ state, photon)
        return np.einsum("ab,bxy->axy", unitary, evolved)

    return decoded(plus_y, decoder_a), decoded(purified, decoder_b)


def check_dilation():
    size = 14
    lowering = np.diag(np.sqrt(np.arange(1, size)), 1)
    quadrature = lowering + lowering.T
    for gamma, duration in [(0.2, 0.01), (0.8, 0.3), (2.0, 0.8)]:
        probability, amplitude, _ = vacuum_dilation_parameters(gamma, duration, 0)
        displacement = expm(-0.5j * np.sqrt(probability) * quadrature)
        for frequency in [-0.4 / duration, 0.0, 0.3 / duration]:
            branch_a, branch_b = branch_states(gamma, duration, frequency, size)
            recovered = np.einsum("xy,ayz->axz", displacement, branch_a)
            np.testing.assert_allclose(
                np.vdot(branch_b, recovered),
                exact_overlap(gamma, duration, frequency),
                atol=2e-13,
                rtol=0,
            )

        step = 1e-5 / duration
        tangent = (
            exact_overlap(gamma, duration, step)
            - exact_overlap(gamma, duration, -step)
        ) / (2 * step)
        mean_emission_time = 1 / gamma - duration / np.expm1(gamma * duration)
        expected_tangent = -1j * np.exp(-probability / 8) * (
            duration * amplitude * (4 + probability)
            + mean_emission_time * probability * (5 - amplitude)
        ) / 16
        np.testing.assert_allclose(tangent, expected_tangent, atol=2e-11 * duration, rtol=0)


def check_one_scalar():
    """Apply the endpoint phase using only the sum of two quadratures."""
    gamma, duration, frequency = 0.8, 0.3, 0.4
    size = 14
    probability, _, _ = vacuum_dilation_parameters(gamma, duration, frequency)
    lowering = np.diag(np.sqrt(np.arange(1, size)), 1)
    outcomes, basis = np.linalg.eigh(lowering + lowering.T)
    branch_a, branch_b = branch_states(gamma, duration, frequency, size)
    projected_a = np.einsum("xy,ayz->axz", basis.T, branch_a)
    projected_b = np.einsum("xy,ayz->axz", basis.T, branch_b)
    overlaps = np.einsum("axz,axz->x", projected_b.conj(), projected_a)
    balanced_values = (outcomes[:, None] + outcomes[None, :]) / np.sqrt(2)
    endpoint_phase = np.exp(-0.5j * np.sqrt(2 * probability) * balanced_values)
    observed_overlap = np.sum(np.outer(overlaps, overlaps) * endpoint_phase)
    np.testing.assert_allclose(
        observed_overlap, exact_overlap(gamma, duration, frequency) ** 2, atol=2e-13, rtol=0
    )


def tensor_product(vectors):
    product = np.array([1.0])
    for vector in vectors:
        product = np.kron(product, vector)
    return product


def check_hidden_counts():
    """Compute normal-ordered moments using explicit orthogonal spatial modes."""
    zero, one = np.eye(2)
    lower = np.outer(zero, one)
    for n in range(2, 8):
        lowering = [
            tensor_product([lower if j == i else np.eye(2) for j in range(n)])
            .reshape(2**n, 2**n)
            for i in range(n)
        ]
        rows = null_space(np.ones((1, n))).T
        hidden_jumps = np.einsum("ai,ijk->ajk", rows, lowering)
        plus_y = (zero + 1j * one) / np.sqrt(2)
        minus_y = plus_y.conjugate()
        branches = [
            [(0.5, tensor_product([plus_y] * n)), (0.5, tensor_product([minus_y] * n))],
            [(0.75, tensor_product([zero] * n)), (0.25, tensor_product([one] * n))],
        ]
        expected = [
            (n - 1) * (n**2 + 3 * n - 2) / (16 * n),
            (n - 1) * (n**2 - 2 * n + 2) / (4 * n),
        ]
        for states, second_expected in zip(branches, expected):
            first = second = 0.0
            for weight, state in states:
                one_jump = hidden_jumps @ state
                two_jumps = np.einsum("aij,bj->abi", hidden_jumps, one_jump)
                first += weight * np.linalg.norm(one_jump) ** 2
                second += weight * np.linalg.norm(two_jumps) ** 2
            np.testing.assert_allclose(first, (n - 1) / 4, atol=1e-12, rtol=0)
            np.testing.assert_allclose(second, second_expected, atol=1e-12, rtol=0)


def check_cadence_limit():
    gamma = total_exposure = 1.0
    for scaled_spacing in (0.2, 0.8, 2.0):
        n = 4000
        bins = round(n / scaled_spacing)
        duration = total_exposure / bins
        probability, amplitude, _ = vacuum_dilation_parameters(gamma, duration, 0)
        visibility = exact_overlap(gamma, duration, 0).real
        mean_emission_time = 1 / gamma - duration / np.expm1(gamma * duration)
        phase_slope = np.exp(-probability / 8) * (
            duration * amplitude.real * (4 + probability)
            + mean_emission_time * probability * (5 - amplitude.real)
        ) / (16 * visibility)
        fraction = np.exp(2 * n * bins * np.log(visibility)) * (
            4 * phase_slope / duration
        ) ** 2
        np.testing.assert_allclose(fraction, np.exp(-29 * scaled_spacing / 64), rtol=1e-3)


if __name__ == "__main__":
    check_dilation()
    check_one_scalar()
    check_hidden_counts()
    check_cadence_limit()
    print("Finite-bin dilation, endpoint phase, hidden photon moments and cadence checks passed.")

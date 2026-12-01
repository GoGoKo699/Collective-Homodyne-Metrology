"""Check loss and finite recovery for small arrays using exact channel matrices."""

from math import ceil, exp, sqrt

import numpy as np
from scipy.linalg import expm_frechet, null_space


def tensor_power(vector, count):
    result = np.ones(1, dtype=complex)
    for _ in range(count):
        result = np.kron(result, vector)
    return result


def embedded_lowerings(count):
    """Put each lowering on its sensor and tensor with the purification tag."""
    lowering = np.array([[0, 1], [0, 0]])
    return np.array([
        np.kron(np.kron(np.eye(2**site), lowering), np.eye(2 ** (count - site)))
        for site in range(count)
    ])


def purified_branches(count):
    tag_zero, tag_one = np.eye(2)
    plus_y = np.array([1, 1j]) / sqrt(2)
    minus_y = np.array([1, -1j]) / sqrt(2)
    first = (
        np.kron(tensor_power(plus_y, count), tag_zero)
        + np.kron(tensor_power(minus_y, count), tag_one)
    ) / sqrt(2)
    second = (
        sqrt(0.75) * np.kron(tensor_power(tag_zero, count), tag_zero)
        + 0.5 * np.kron(tensor_power(tag_one, count), tag_one)
    )
    return first, second


def syndrome_basis(branch, collective, quadrature, residual_modes):
    # gamma=1. The clean jump syndromes have norm 1/2 in both branches.
    vectors = [branch, 2 * (quadrature @ branch)]
    vectors.extend(2 * (mode @ branch) for mode in residual_modes)
    clean = np.column_stack(vectors)
    lost = collective @ branch
    remainder = lost - clean @ (clean.conj().T @ lost)
    basis = np.column_stack((clean, remainder / np.linalg.norm(remainder)))
    np.testing.assert_allclose(basis.conj().T @ basis, np.eye(len(vectors) + 1), atol=1e-12)
    return basis


def check_case(count, efficiency, duration, nominal_frequency):
    # The other noiseless tag makes the logical branches orthogonal and is
    # preserved by the physical channel. Simulate only the off-diagonal block.
    lowerings = embedded_lowerings(count)
    identity = np.eye(lowerings.shape[1])
    uniform_row = np.ones((1, count)) / sqrt(count)
    mixer = np.vstack((uniform_row, null_space(uniform_row).T))
    collective, *residual_modes = np.einsum("ij,jab->iab", mixer, lowerings)
    quadrature = (collective + collective.conj().T) / 2
    feedback = (collective - collective.conj().T) / (2j)
    drift = efficiency * (quadrature @ feedback + feedback @ quadrature) / 2
    excitation = sum(lowering.conj().T @ lowering for lowering in lowerings)

    first, second = purified_branches(count)
    first_syndromes = syndrome_basis(first, collective, quadrature, residual_modes)
    second_syndromes = syndrome_basis(second, collective, quadrature, residual_modes)
    initial_off_diagonal = np.outer(first, second.conj()).flatten(order="F")

    def recovered_coherence(vector):
        block = vector.reshape(identity.shape, order="F")
        return np.trace(first_syndromes.conj().T @ block @ second_syndromes)

    def commutator_generator(hamiltonian):
        return -1j * (np.kron(identity, hamiltonian) - np.kron(hamiltonian.T, identity))

    derivative = commutator_generator(excitation)
    generator = nominal_frequency * derivative + commutator_generator(drift)
    jumps = [sqrt(efficiency) * quadrature, *residual_modes, sqrt(1 - efficiency) * collective]
    for jump in jumps:
        intensity = jump.conj().T @ jump
        generator += np.kron(jump.conj(), jump)
        generator -= (np.kron(identity, intensity) + np.kron(intensity.T, identity)) / 2

    gap = count / 4
    decay_rate = (1 - efficiency) * (count + 1 - sqrt(3 * count)) / 8
    expected_generator = -decay_rate - 1j * nominal_frequency * gap
    np.testing.assert_allclose(
        recovered_coherence(generator @ initial_off_diagonal), expected_generator, atol=1e-12
    )
    ideal_coherence = np.exp(duration * expected_generator)
    ideal_derivative = -1j * duration * gap * ideal_coherence
    ideal_slope = duration * gap * exp(-decay_rate * duration)
    nominal_phase = np.exp(1j * nominal_frequency * gap * duration)
    generator_bound = count * (abs(nominal_frequency) + 3)
    cadence_bound = exp(-decay_rate * duration) / (
        8 * (2 * generator_bound + duration * generator_bound**2)
    )

    slope_fraction = 0.0
    for target_cadence in (cadence_bound, cadence_bound / 2):
        steps = ceil(duration / target_cadence)
        cadence = duration / steps
        step, step_derivative = expm_frechet(cadence * generator, cadence * derivative)
        factor = recovered_coherence(step @ initial_off_diagonal)
        factor_derivative = recovered_coherence(step_derivative @ initial_off_diagonal)
        actual_derivative = steps * factor ** (steps - 1) * factor_derivative
        derivative_bound = duration * cadence * count * (2 * generator_bound + duration * generator_bound**2)
        assert abs(actual_derivative - ideal_derivative) <= derivative_bound + 1e-12
        slope_fraction = abs((nominal_phase * actual_derivative).imag) / ideal_slope
        assert slope_fraction >= 0.5 - 1e-12

    print(f"{count:>5}  {efficiency:>10.1f}  {decay_rate:>12.6f}  {slope_fraction:>16.6f}")


if __name__ == "__main__":
    print("Probes  Efficiency    Decay rate    Slope fraction")
    for probe_count in (1, 2, 3):
        for detector_efficiency in (0.0, 0.4, 1.0):
            check_case(probe_count, detector_efficiency, duration=0.4, nominal_frequency=0.3)
    print("Passed all 9 loss and finite-cadence checks.")

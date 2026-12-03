# Two emitters and one photocurrent

Take two independent qubits with vacuum decay rate $`\gamma`$ and unknown frequency $`\omega`$. Write $`\sigma_j^-=|0\rangle_j\langle1|`$ and $`N=\sigma_1^+\sigma_1^-+\sigma_2^+\sigma_2^-`$. The signal Hamiltonian is $`\omega N`$. A balanced splitter exposes the symmetric optical mode with system operator $`C=(\sigma_1^-+\sigma_2^-)/\sqrt 2`$. The antisymmetric mode, with operator $`D=(\sigma_1^--\sigma_2^-)/\sqrt 2`$, remains unmeasured. Both actual emission operators carry the factor $`\sqrt{\gamma}`$.

Measure the amplitude quadrature of the symmetric mode. Use each photocurrent increment to apply the local drives whose net feedback operator is $`\sqrt{\gamma}B`$, with $`B=(C-C^\dagger)/(2i)`$. In the resulting averaged channel the balanced residual error is $`Q=(C+C^\dagger)/2`$, in dimensionless units. The antisymmetric error $`D`$ remains. See the [feedback and recovery proof](../science/feedback-code.md) for the drift correction and the fast-correction limit.

## Prepare and compare the two code branches

Let $`|\pm y\rangle=(|0\rangle\pm i|1\rangle)/\sqrt2`$. Use two noiseless tag qubits with orthogonal labels $`00,01,10,11`$. The logical states are

```math
\begin{aligned}
|0_L\rangle
 &= \tfrac{1}{\sqrt 2}|+y,+y\rangle|00\rangle
   +\tfrac{1}{\sqrt 2}|-y,-y\rangle|01\rangle,\\
|1_L\rangle
 &= \tfrac{\sqrt 3}{2}|00\rangle|10\rangle
   +\tfrac12|11\rangle|11\rangle .
\end{aligned}
```

For a probe operator such as $`D^\dagger D`$, distinct tag labels eliminate off-diagonal contributions to either branch's expectation. Within the first branch, each probe has excitation probability $`1/2`$ and the product-state cross moment $`\langle\sigma_1^+\sigma_2^-\rangle=1/4`$. Within the second branch, every probe is excited with probability $`1/4`$ and that cross moment vanishes.

```math
\langle D^\dagger D\rangle
=\tfrac12\langle N-\sigma_1^+\sigma_2^--\sigma_2^+\sigma_1^-\rangle
=\tfrac14
```

This equality holds on both branches, despite their different excitation numbers. Likewise $`Q=(X_1+X_2)/(2\sqrt2)`$, where $`X_j`$ is Pauli $`X`$ on site $`j`$. Each listed probe product state has zero $`\langle X_1 X_2\rangle`$, so $`\langle Q^2\rangle=1/4`$ on either branch. Exchange symmetry makes $`\langle Q^\dagger D\rangle=0`$ because $`Q`$ is symmetric and $`D`$ antisymmetric. The means $`\langle Q\rangle`$ and $`\langle D\rangle`$ also vanish. Thus the error Gram matrix of $`(I,Q,D)`$ is $`\mathrm{diag}(1,1/4,1/4)`$ on each branch, and every cross-branch matrix element vanishes by tag orthogonality.

This means a joint recovery can distinguish the ranges for $`I,Q,D`$ while learning nothing about the logical branch. The averaged feedback drift also compresses to zero. In dimensionless units it is $`(C^2-(C^\dagger)^2)/(4i)`$. Here $`C^2=\sigma_1^-\sigma_2^-`$, whose expectation is $`-1/4`$ in either $`y`$-polarized product state and zero in either occupation eigenstate. Each expectation is real, so the two terms of the drift cancel in each branch.

## Read the accumulated phase

The two eigenvalues of the compressed $`N`$ are $`1`$ and $`1/2`$. Prepare the equal logical superposition, apply the monitored feedback and fast recovery for time $`t`$, then read out the logical phase. In a logical basis with the common phase removed, the limit state is

```math
|\psi_\omega(t)\rangle=\tfrac{1}{\sqrt{2}}\bigl(|0_L\rangle+e^{i\omega t/2}|1_L\rangle\bigr).
```

A logical $`Y`$ measurement at operating point $`\omega=0`$ has probabilities $`p_\pm=(1\pm\sin(\omega t/2))/2`$. Their Fisher information is $`t^2/4`$, equal to the terminal-state quantum Fisher information. A phase offset in the readout gives the same local calculation about another reference frequency.

At two emitters the full counting converse gives $`F_Q\leq 8t/\gamma`$ for any allowed count protocol, including adaptive passive spatial mixing. This example demonstrates the mechanism at small $`n`$. The many-emitter separation compares a guarantee $`n^2t^2/16`$ with the bound $`4nt/\gamma`$, so the guarantee strictly exceeds the counting bound when $`n\gamma t>64`$. The two-emitter realization uses both optical paths, feedback on both probes, two tag qubits and a joint recovery.

## Calculate a finite-bin visibility

For the [endpoint protocol](../science/bin-homodyne.md), take eight emitters, $`\gamma=T=1`$ in the chosen units, and 20 bins of length $`h=0.05`$. The decay probability is $`p\approx0.04877`$. The exact site response has nominal overlap $`v(0)\approx0.999458`$ and phase slope of absolute value $`0.012574`$. Multiplying across eight sites and 20 bins gives terminal visibility $`|v(0)|^{160}\approx0.91689`$. The terminal binary Fisher information is about 3.403, compared with 4 from the continuous-feedback code in its fast-correction limit. The endpoint experiment uses eight auxiliary qubits, the logical qubit and one scalar per bin.

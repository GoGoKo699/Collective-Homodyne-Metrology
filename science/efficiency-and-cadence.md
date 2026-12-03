# Detector efficiency and correction cadence

Consider the balanced output receiver with sensing Hamiltonian $`\omega N`$, where $`N=\sum_{j=1}^n |1\rangle\langle1|_j`$. Each probe has amplitude-damping rate $`\gamma>0`$. Write $`c=\sqrt{\gamma/n}\sum_j\sigma_j^-`$ for the balanced jump and $`c_a`$ for the remaining $`n-1`$ orthogonal output jumps. The balanced output passes through a beam splitter of transmissivity $`\eta`$ with vacuum in the ancillary port. The reflected output and the $`c_a`$ outputs are inaccessible. The results use local frequency Fisher information and zero-delay controls. Total exposure $`T`$ counts all runs. Preparation, recovery and readout are ideal operations outside that exposure budget.

## Information at efficiency below one

Let $`\varepsilon=1-\eta`$. For $`0\le\eta<1`$, any causal sensing protocol satisfies

```math
F_Q(T)\le\min\{n^2T^2,\,4T M_\eta\},\qquad
M_\eta=\frac{1}{\gamma}\max_{0\le m\le n,\ m\in\mathbb Z}
\left[m+\frac{\eta}{n\varepsilon}m(n-m+1)\right]
\le\frac{n}{\gamma\varepsilon}.
```

This allows the controller to retain the collected field coherently, process its temporal modes causally, and use arbitrary noiseless ancillas and probe controls. The controller acts on the probes and accessible outputs. It has no access to the incoming vacuum or the discarded output fields. Measurement records can be included in the accessible output. The term $`n^2T^2`$ is the noiseless spectral bound. It follows by centering the generator $`N`$ and bounding its norm in the dilation by $`n/2`$ at every time.

To obtain the second bound, first consider a free exposure interval of duration $`\delta`$. Use the time- and mode-resolved Fock basis for all output fields to expand its Stinespring isometry. On the input subspace of excitation number $`m`$, the amplitude of a trajectory acquires the scalar frequency phase

```math
\exp[-i\omega A],\qquad A=\int_0^\delta (m-K(s))\,ds,
```

where $`K(s)`$ counts all emissions through time $`s`$. All output jumps lower excitation by one, and the total no-jump rate operator is $`\gamma N`$. These facts give the phase expression even when the jump mode is a spatial superposition.

Rephase the inaccessible output basis vectors by $`\exp(i\omega B)`$, with $`B`$ the weighted count of hidden emissions over the interval. Give weight $`1/\gamma`$ to the $`c_a`$ modes and $`1/(\gamma\varepsilon)`$ to the lost balanced mode $`\sqrt\varepsilon c`$. This is a purification gauge on the hidden field alone. For the purpose of computing inner products of the dilation, resolve all output records including the collected field. With $`L_b`$ running over the hidden jumps and $`w_b`$ the corresponding weights, their conditional intensity operator obeys

```math
\sum_b w_b L_b^\dagger L_b=N.
```

Thus $`B-A`$ is the terminal value of a compensated counting martingale on every fixed input excitation sector. Its mean is zero, and its second moment by the counting-process isometry is bounded by $`\delta M_\eta`$, since

```math
\sum_b w_b^2 L_b^\dagger L_b
=\frac N\gamma+\frac{\eta}{\gamma^2\varepsilon}c^\dagger c.
```

For fixed $`m`$, this last operator has maximal eigenvalue $`\gamma^{-1}[m+\eta m(n-m+1)/(n\varepsilon)]`$. Indeed $`c^\dagger c=(\gamma/n)J_+J_-`$, whose maximum at fixed $`m`$ is in the fully symmetric spin sector. The coarser norm bound follows directly from $`c^\dagger c\preceq \gamma N`$. Distinct input excitation sectors end in orthogonal probe sectors for a fixed output basis vector, so these moment identities also hold as operator statements on the full input space. In the chosen gauge the free-block isometry $`V_\omega`$ has

```math
V_\omega^\dagger\partial_\omega V_\omega=0,\qquad
(\partial_\omega V_\omega)^\dagger(\partial_\omega V_\omega)
\preceq \delta M_\eta I.
```

The free-block second moment is the displayed intensity operator times $`(1-e^{-\gamma\delta})/\gamma`$ before taking its norm. Both $`N`$ and $`c^\dagger c`$ decay as $`e^{-\gamma s}`$ under the free adjoint master equation, since each population and each coherence term $`\sigma_j^+\sigma_k^-`$ with $`j\ne k`$ decays at rate $`\gamma`$.

Retaining the collected output does not alter these contractions. The complete output basis was used to evaluate the inner products, and the gauge acts only on the lost outputs. In a product of exposure blocks interleaved with parameter-independent dilated controller operations, the derivative vectors from distinct blocks are orthogonal by the first identity. Their squared norms sum to at most $`TM_\eta`$. The QFI of the accessible state is bounded by four times that purified squared norm. Classical feedback is included by dilating the operations while keeping their records. The derivative bound is uniform in the frequency, so the gauged purifications at frequencies separated by $`d\omega`$ have distance at most $`\sqrt{TM_\eta}|d\omega|`$. The corresponding Hellinger bound holds for every finite-outcome accessible test and passes to limits of the finite causal circuits by convergence of the test probabilities. Taking the local limit and optimizing the test extends the QFI bound to continuous controls and feedback realized by such limits.

## Attainment in order with one homodyne current

Decompose $`c=Q+iP`$, with $`Q,P`$ Hermitian. Homodyne the transmitted output and feed its unit-variance current back with generator $`\sqrt\eta P`$. After averaging the used current, the jumps are $`\sqrt\eta Q`$, $`c_a`$, and $`\sqrt\varepsilon c`$. The deterministic feedback drift is $`\eta\{Q,P\}/2`$ in addition to $`\omega N`$.

Use the code whose two probe marginals are

```math
\rho_A=\tfrac12(|{+y}\rangle\langle{+y}|^{\otimes n}
                    +|{-y}\rangle\langle{-y}|^{\otimes n}),\qquad
\rho_B=\tfrac34|0^n\rangle\langle0^n|+\tfrac14|1^n\rangle\langle1^n|,
```

where $`|\pm y\rangle=(|0\rangle\pm i|1\rangle)/\sqrt2`$. Purify the marginals and label the logical branches on disjoint, noiseless tags. The two branches have a signal gap $`n/4`$, matching Gram matrices for $`I,Q,c_a`$, and equal zero expectation for the feedback drift. For the lost balanced jump, its vectors from the two codewords are orthogonal to the codewords themselves by excitation parity of the marginals. They are orthogonal to the residual $`c_a`$ syndromes by permutation symmetry. The overlap with the normalized $`Q`$ syndrome is

```math
\sqrt\gamma(1/2,1/4),
```

in logical order $`A,B`$. To see this, use $`\langle Q^2\rangle=\gamma/4`$ in both branches and $`\langle QP\rangle_A=0`$, $`\langle QP\rangle_B=i\gamma/8`$, so $`\langle Qc\rangle_A=\gamma/4`$ and $`\langle Qc\rangle_B=\gamma/8`$. The remaining loss vector in each branch has norm $`\sqrt\gamma(\sqrt n/2,\sqrt3/4)`$ respectively. This follows from $`\langle c^\dagger c\rangle_A=\gamma(n+1)/4`$ and $`\langle c^\dagger c\rangle_B=\gamma/4`$.

Choose the recovery isometry to map each branch's normalized remainder to the same extra syndrome. The branch tags make their supports orthogonal, so this condition is compatible with the recovery of $`I,Q,c_a`$. Then the lost balanced jump contributes two real diagonal logical jumps of amplitudes $`\sqrt{\varepsilon\gamma}(1/2,1/4)`$ and $`\sqrt{\varepsilon\gamma}(\sqrt n/2,\sqrt3/4)`$. The anticommutator terms project to their squared amplitudes. Each real diagonal jump of amplitudes $`(a,b)`$ damps logical coherence at rate $`(a-b)^2/2`$. After taking the fast-recovery limit, the two logical populations remain fixed and the coherence decays at rate

```math
\lambda=\frac{\varepsilon\gamma}{8}(n+1-\sqrt{3n}).
```

One equatorial logical Ramsey interrogation of duration $`t`$ therefore gives

```math
F_{\mathrm{Ramsey}}(t)=\frac{n^2t^2}{16}e^{-2\lambda t}.
```

A known nominal frequency sets the final quadrature. No record is postselected. For total exposure $`T`$ take $`r=\max\{1,\lceil\gamma\varepsilon nT\rceil\}`$ independent interrogations of duration $`T/r`$. Since $`\lambda\le\gamma\varepsilon n/8`$, these measurements give

```math
F_{\mathrm{Ramsey,total}}(T)\ge\frac{e^{-1/4}}{32}
\min\{n^2T^2,\ nT/(\gamma\varepsilon)\}.
```

Use the first branch of the minimum at $`\varepsilon=0`$. At $`\eta=0`$ the current control is off and the same recovery can still be used. For intermediate efficiency this construction recovers the optimal order even against coherent access to the collected field. At fixed positive $`\gamma,T`$, the efficiency window for quadratic information in $`n`$ is $`1-\eta=O(1/n)`$.

## A sufficient finite recovery cadence

Keep the homodyne measurement and its feedback continuous and instantaneous. Discretize only the probe recovery, at intervals $`h=t/m_h`$ for an integer $`m_h\ge1`$. Let $`\mathcal E`$ encode the logical qubit isometrically, let $`\mathcal R`$ be the recovery with a logical output, and denote the physical feedback-averaged Lindbladian by $`\mathcal L_\omega`$. One actual logical step and its ideal counterpart are

```math
\Phi_h=\mathcal R e^{h\mathcal L_\omega}\mathcal E,\qquad
\Psi_h=e^{h\mathcal A_\omega},\qquad
\mathcal A_\omega=\mathcal R\mathcal L_\omega\mathcal E.
```

The logical generator $`\mathcal A_\omega`$ is the rotation and dephasing just calculated. On a nominal-frequency region $`|\omega|\le W`$, put $`K=n(W+3\gamma)`$ and $`D=n`$. Both generators have diamond norm at most $`K`$, and both derivatives at most $`D`$. For the physical generator, the dissipative part is bounded by twice the operator norm of its combined jump intensity,

```math
\sum_a c_a^\dagger c_a+\eta Q^2+\varepsilon c^\dagger c
=\gamma N+\eta(Q^2-c^\dagger c)\preceq(5\gamma n/4)I.
```

Here the completely positive gain term has diamond norm equal to the norm of its intensity. The drift commutator contributes at most $`\gamma n/2`$ because $`\|Q\|=\|P\|=\sqrt{\gamma n}/2`$. Centering the signal adds at most $`nW`$ to the generator bound and gives the stated derivative bound. Encoding and recovery are contractions. Contractivity of Lindblad semigroups and their integral Taylor formulas give

```math
\|\Phi_h-\Psi_h\|_\diamond\le h^2K^2,\qquad
\|\partial_\omega(\Phi_h-\Psi_h)\|_\diamond\le2h^2KD.
```

For the derivative, subtract $`h\partial_\omega\mathcal L_\omega`$ in the Duhamel integral and use $`\|e^{s\mathcal L_\omega}-I\|_\diamond\le sK`$ on both sides of the inserted derivative. The logical integral has the same bound, and the linear terms coincide. Telescoping the powers and differentiating gives

```math
\|\partial_\omega(\Phi_h^{m_h}-\Psi_h^{m_h})\|_\diamond
\le thD(2K+tK^2).
```

The ideal equatorial observable at the nominal phase has slope of absolute value $`nt e^{-\lambda t}/4`$. Its actual slope retains at least half that value if

```math
h\le\frac{e^{-\lambda t}}{8(2K+tK^2)}.
```

For a binary observable with mean $`u(\omega)`$, its Fisher information is $`(u')^2/(1-u^2)`$ when $`|u|<1`$. A nonzero slope at the nominal interior point guarantees this condition. Consequently the finite-cadence protocol still gives at least $`n^2t^2e^{-2\lambda t}/64`$ per interrogation. At fixed $`t,W,\gamma`$ and bounded $`\lambda t`$, the displayed condition gives a sufficient interval of order $`n^{-2}`$. It is a guarantee for the specified recovery clock, with ideal reset and no charged elapsed control time. The bandwidth and propagation delay of the optical receiver and its feedback loop are separate from this correction interval. [A different protocol](bin-homodyne.md) uses a single matched quadrature value per free bin and supplies one noiseless auxiliary qubit per probe. Its boundary-only response has an explicit quadratic-information guarantee at spacing of order $`1/n`$.

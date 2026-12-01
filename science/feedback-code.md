# A code for one homodyne output

## Model and claim

During exposure $`t`$, $`n`$ two-level probes acquire a common frequency $`\omega`$ through $`H_\omega=\omega N`$, where $`N=\sum_{i=1}^n |1\rangle\langle 1|_i`$. Independent Markov vacuum baths have couplings $`L_i=\sqrt{\gamma}\,\sigma_i^-`$ with the same rate $`\gamma>0`$. An instantaneous passive spatial interferometer sends the balanced mode $`c_0=n^{-1/2}\sum_i L_i`$ to one phase-locked homodyne receiver. Orthogonal modes $`c_a`$, $`1\le a\lt n`$, are inaccessible. The receiver drives local feedback in the zero-delay limit. The probes, a noiseless register and ideal recovery operations are available. The metrological criterion is local Fisher information at a nominal frequency.

The following code and recovery attain terminal Fisher information $`n^2t^2/16`$ at unit efficiency in the fast-recovery limit. For each fixed $`n`$ take the correction spacing to zero first. [Efficiency and cadence](efficiency-and-cadence.md) gives a nonzero-spacing guarantee. Set $`\hbar=1`$ throughout.

## Change the measured jump

Write $`Q=(c_0+c_0^\dagger)/2`$ and $`B=(c_0-c_0^\dagger)/(2i)`$. Homodyne detection of the real quadrature and instantaneous feedback Hamiltonian $`B`$ times the normalized current give the feedback-averaged Markov generator
```math
\mathcal L_\omega(\rho)
=-i[\,\omega N+(QB+BQ)/2,\rho\,]+\mathcal D[Q](\rho)+\sum_{a=1}^{n-1}\mathcal D[c_a](\rho).
```
Here $`\mathcal D[L](\rho)=L\rho L^\dagger-(L^\dagger L\rho+\rho L^\dagger L)/2`$. In the [Wiseman–Milburn feedback law](https://doi.org/10.1103/PhysRevLett.70.548), the detected jump becomes $`c_0-iB=Q`$ and the drift is $`(c_0^\dagger B+Bc_0)/2`$. The current must be processed in real time. After applying feedback, this protocol discards the record.

A lossless tree of $`n-1`$ beam splitters can extract the normalized sum by weighting each combination by the square roots of the sizes of its two subarrays. A balanced tree has logarithmic depth. The phase reference spans every input path. Feedback uses the same classical current on $`n`$ local $`Y`$ drives with coefficient $`\sqrt{\gamma}/(2\sqrt n)`$ each. Phase-locked homodyne at every port followed by current summing can implement the same coarse-grained instrument if $`n`$ local receivers are supplied.

## Prepare the logical qubit

Let $`|\pm y\rangle=(|0\rangle\pm i|1\rangle)/\sqrt 2`$. Use two noiseless tag qubits and prepare
```math
|0_L\rangle =
\frac{|+y\rangle^{\otimes n}|00\rangle+|-y\rangle^{\otimes n}|01\rangle}{\sqrt2}.
```
```math
|1_L\rangle =
\frac{\sqrt 3}{2}|0\rangle^{\otimes n}|10\rangle
+\frac12 |1\rangle^{\otimes n}|11\rangle.
```
The first tag carries the logical label and the second purifies the two probe marginals. The reduced probe states are, respectively, the equal mixture of the two $`Y`$ product states and the $`3:1`$ mixture of the empty and fully excited states. For $`n\ge3`$, normalized coherent superpositions of each pair of product states preserve the moments of operators supported on at most two sites. In this variant a single disjoint logical tag suffices. The two-tag version below works for every $`n`$.

## Correct the changed noise

Let $`P`$ project onto the two codewords. Both probe marginals are permutation and parity invariant. Parity makes each first moment of $`Q`$ and $`c_a`$ zero. The lowering covariance matrices $`M_{ij}=\langle L_i^\dagger L_j\rangle`$ are
```math
M^{(0)}=\frac{\gamma}{4}(I+\mathbf 1\mathbf 1^{\mathrm{T}}),
\qquad
M^{(1)}=\frac{\gamma}{4}I.
```
For the first branch, diagonal entries are $`\gamma/2`$ and off-diagonal entries are $`\gamma/4`$. For the second branch, the diagonal is $`\gamma/4`$ and off-diagonal entries vanish. Each residual mode is orthogonal to $`\mathbf 1`$, so the two residual Gram matrices are $`\gamma I/4`$. By permutation symmetry, the functional $`c\mapsto\langle Qc\rangle`$ is proportional to the sum of a mode's coefficients, giving $`\langle Qc_a\rangle=0`$ on both branches. Finally $`Q=\sqrt{\gamma}\sum_i X_i/(2\sqrt n)`$, and the $`X_iX_j`$ moments for distinct $`i,j`$ are zero in both marginals. Hence $`\langle Q^2\rangle=\gamma/4`$.

Probe-only operators have zero matrix elements between the two disjoint logical tags. With error set $`E=(I,Q,c_1,\ldots,c_{n-1})`$, the identities above give
```math
PE_r^\dagger E_sP=g_r\delta_{rs}P,
\qquad
g_0=1,\quad g_r=\gamma/4\ \ (r>0).
```
These are the Knill–Laflamme conditions. For each $`r`$, map $`E_r|b_L\rangle/\sqrt{g_r}`$ to $`|b_L\rangle|r\rangle`$ for $`b=0,1`$ and discard the syndrome. The input vectors are orthonormal, so this defines an isometry on their span and extends to a trace-preserving recovery by completing its action on the orthogonal complement. The same recovery removes the first-order dissipator contribution. For a Hamiltonian $`H`$, the first-order retained term is the commutator with $`PHP`$. This follows by expanding the interval channel to first order, tracing orthogonal syndrome labels, and multiplying the resulting maps. The [finite-spacing proof](efficiency-and-cadence.md) controls the neglected terms.

The feedback drift has zero projection. In either $`Y`$ product state $`B`$ has definite value and $`\langle Q\rangle=0`$. In either number product state the anticommutator has zero expectation because onsite anticommutators vanish and distinct-site moments factor. Thus $`P(QB+BQ)P=0`$.

## Read out the frequency

The two logical expectations of $`N`$ are $`n/2`$ and $`n/4`$. After balanced logical preparation, the readout is a Ramsey measurement in quadrature with the logical phase at the nominal frequency. The derivative of that phase with respect to $`\omega`$ is $`nt/4`$, giving Fisher information $`n^2t^2/16`$ on the logical qubit. This readout needs no classical record after feedback.

The signal gap $`n/4`$ is leading-order optimal among exact codes for this feedback-averaged generator. Indeed, exact correction fixes the compression of $`\sum_{a=1}^{n-1}c_a^\dagger c_a=\gamma N-c_0^\dagger c_0`$ to a scalar. The spectral diameter of the logical $`N`$ therefore obeys
```math
\mathrm{diam}(PNP|_{\mathrm{code}})
\le \frac{\|c_0^\dagger c_0\|}{\gamma}
= \frac{\lfloor(n+1)^2/4\rfloor}{n}.
```
To obtain the norm, write $`c_0=\sqrt{\gamma/n}\,J_-`$ for the collective spin. In a spin-$`j`$ block the eigenvalue of $`J_+J_-`$ at magnetic number $`m`$ is $`(j+m)(j-m+1)`$. Maximizing over $`j`$ and $`m`$ gives the symmetric block $`j=n/2`$ and the integer excitation maximizing $`k(n-k+1)`$. The upper and lower gap bounds both have leading coefficient $`1/4`$. This upper bound is about exact correction after feedback averaging. The [counting proof](counting-converse.md) uses a different argument for adaptive receiver classes.

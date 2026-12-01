# Fisher information from time-resolved counts

The signal Hamiltonian is $`\omega N`$, where $`N=\sum_{i=1}^n n_i`$ and $`n_i=|1\rangle\langle1|_i`$. Independent vacuum inputs produce $`L_i=\sqrt{\gamma}\,\sigma_i^-`$ at rate $`\gamma>0`$. Define $`F_Q`$ for the joint output that includes the final quantum registers and the full accessible classical record. The controls may use any noiseless ancillas. Their dependence on previous outcomes is unrestricted, and their action at a specified history is fixed independently of the unknown frequency.

## Passive spatial mixing and counting

**Theorem.** An undisplaced photon counter can report every output port and arrival time, after arbitrary instantaneous passive spatial mixing with vacuum auxiliaries. The mixer may depend on the preceding record. For any causal probe control in this model and total interrogation time $`t`$,

```math
F_Q \le \frac{4nt}{\gamma}.
```

This includes continuous control, immediate pulses conditioned on each click, and stopping rules implemented by a causal controller subject to the stated interrogation time. The bound also holds if some count data are discarded. The detector class allows passive mixing between spatial paths at the same time. Optical storage and interference between different arrival times, coherent displacement using an external field, and coherent access to multiple output modes define different detection models.

### Path operators and an unobservable phase

At a given time and history $`r`$, the output jump operators are $`C_a=\sum_i U_{ai}L_i`$, where $`U^\dagger U=I_n`$. Thus $`\sum_a C_a^\dagger C_a=\gamma N`$ at every history. Allow an arbitrary control Hamiltonian $`H_r(s)`$ on the probes and ancillas between clicks. For a path up to time $`s`$, let $`x_r(s)=K_r(s;\omega)|\psi\rangle`$ be its unnormalized amplitude for a purified initial state $`|\psi\rangle`$. These amplitudes form a normalized vector in the direct integral over histories. Measuring the history register and returning the conditional quantum registers implements the physical instrument. For continuous arrival times the history measurement is the projection-valued measure that multiplies by indicators of record events. The instrument is invariant under multiplication by a scalar phase on each branch.

Use the phase $`e^{i\omega k_r/\gamma}`$ for a path with $`k_r`$ clicks. This phase can be inserted after each click. With it included in $`K_r`$, set $`y_r=\partial_\omega x_r`$. Between clicks,

```math
\frac{d x_r}{ds}
=\left[-i(H_r(s)+\omega N)-\frac{\gamma N}{2}\right]x_r,\qquad
\frac{d y_r}{ds}
=\left[-i(H_r(s)+\omega N)-\frac{\gamma N}{2}\right]y_r-iNx_r .
```

At a click in output $`a`$, the path amplitudes become

```math
x_{ra}=e^{i\omega/\gamma}V_{ra} C_a x_r,\qquad
y_{ra}=e^{i\omega/\gamma}V_{ra}(C_a y_r+iC_a x_r/\gamma).
```

Here $`V_{ra}`$ is the control isometry applied immediately using the click record. It can act on the probes and any retained memory. More general outcome-dependent control instruments can be resolved into additional records or coherently dilated. A parameter-independent isometry preserves both the branch weight and the squared tangent norm. Splitting an instrument into additional outcomes preserves their sums. These facts also cover controls at prescribed times or at times determined by prior records and the absence of clicks.

### Cancellation for continuous feedback

Let $`S(s)`$ be the sum and integral of $`\|y_r(s)\|^2`$ over histories through time $`s`$. Integrals use the ordered click times and sums use the port labels and any discrete controller outcomes. Between clicks the contribution to its derivative from each existing path is

```math
-\gamma\langle y_r,Ny_r\rangle
-2\mathrm{Re}\bigl(i\langle y_r,Nx_r\rangle\bigr).
```

A history with one additional click contributes the outgoing squared tangent density. Summing over its port gives

```math
\begin{aligned}
\sum_a \|C_a y_r+iC_a x_r/\gamma\|^2
&=\gamma\langle y_r,Ny_r\rangle
  +2\mathrm{Re}\bigl(i\langle y_r,Nx_r\rangle\bigr)
  +\frac{1}{\gamma}\langle x_r,Nx_r\rangle .
\end{aligned}
```

The first two terms cancel. Each norm-preserving pulse leaves $`S`$ unchanged, including a pulse at the click. The physical click intensity is bounded by $`\gamma n`$, which ensures nonexplosive arrival times even if feedback replenishes excitations. The sum of $`\|x_r(s)\|^2`$ over records equals one, and $`0\le N\le nI`$. Therefore

```math
S(t)=\frac{1}{\gamma}\int_0^t\sum_r
\langle x_r(s),Nx_r(s)\rangle\,ds\le \frac{nt}{\gamma},
```

Here the record sum denotes both discrete sums and time integrals. To justify summing the differentiated ordered-time integrals, first restrict to a fixed number $`k`$ of clicks. Each frequency derivative inserts either $`-iN`$ during a no-click interval or $`i/\gamma`$ at a click. No-click propagators are contractions, and the aggregate squared norm of a jump is bounded by $`\gamma n`$ times the input norm squared, even after a control operation. The norm of the $`k`$-click tangent in the record direct integral is therefore at most $`(ns+k/\gamma)(\gamma n s)^{k/2}/\sqrt{k!}`$, by the triangle inequality and the volume of the ordered simplex. This bound is summable on bounded time intervals, as are the no-click drift and click influx bounds obtained from it. The integrated cancellation starts at $`S(0)=0`$. The squared derivative norm of the normalized history vector is $`S(t)`$. Its pure-state QFI is at most $`4S(t)`$, and measuring the history register and discarding inaccessible registers cannot increase QFI. The classical click record remains part of the accessible state.

For ideal controls specified as limits of physical protocols, use the uniform bound on the rate of change of the Bures angle. For any two frequencies the output Bures angle is at most $`|\omega-\omega'|\sqrt{nt/\gamma}`$. The inequality passes to every trace-norm limit at the two frequencies, so the resulting local Bures metric obeys the same bound. This covers well-defined vanishing-step limits without interchanging a state limit and a frequency derivative.

### Scaling benchmark

A product of equatorial input qubits, evolved for time $`t`$ while ignoring the output, already gives $`F_Q=nt^2e^{-\gamma t}`$. For each qubit the unknown frequency rotates the transverse Bloch vector, whose length is $`e^{-\gamma t/2}`$, without changing its length or its longitudinal component. Thus at fixed positive $`t`$ and $`\gamma`$, the optimized counting class has linear scaling in $`n`$. The [collective homodyne code](feedback-code.md) instead yields $`n^2t^2/16`$ under ideal fast correction. In particular, its QFI exceeds the counting upper bound whenever $`n\gamma t>64`$.

## Coherent access to one unmixed local output

**Theorem.** Suppose only one fixed physical output port $`j`$ is accessible. Its field may be retained coherently, stored across emission times and processed jointly with the probes and control memory. The other $`n-1`$ outputs are unavailable. With independent vacuum inputs and causal controls,

```math
F_Q\le\left(t+2\sqrt{\frac{(n-1)t}{\gamma}}\right)^2.
```

To prove this, first distinguish the frequencies $`\nu`$ and $`\mu`$ multiplying $`n_j`$ and $`N_{\rm rest}=N-n_j`$, respectively. The physical parameter of interest sets $`\nu=\mu=\omega`$. Consider one free interval of duration $`\delta`$, with arbitrary controls applied between intervals. The free vacuum dilation factorizes across physical ports. Keep the $`j`$th output field coherently in the accessible registers. In the other output fields, expand in the time-resolved count basis **only in a purification**. Those registers are inaccessible and eventually traced, so the representation leaves the accessible state unchanged.

For the hidden ports alone, apply the count phase $`e^{i\mu k/\gamma}`$. Write $`W_{\rm rest}(\mu)`$ for their rephased interval isometry. Its two derivative identities are

```math
 W_{\rm rest}^\dagger\partial_\mu W_{\rm rest}=0,\qquad
 (\partial_\mu W_{\rm rest})^\dagger\partial_\mu W_{\rm rest}
 =\frac{1-e^{-\gamma\delta}}{\gamma^2}N_{\rm rest}.
```

For an initial excitation number $`m`$ in the hidden probes, write $`k_u`$ for the hidden count through interval time $`u`$ and $`A=\int_0^\delta(m-k_u)\,du`$. Each jump lowers $`m`$ by one, and the free Kraus operator has phase $`e^{-i\mu A}`$ before rephasing. Every Kraus effect commutes with $`N_{\rm rest}`$. Conditioned on $`m`$, the total count process has intensity $`\gamma(m-k_u)`$. The compensated count $`k_\delta-\gamma A`$ has mean zero and variance $`\gamma\mathbb E A=m(1-e^{-\gamma\delta})`$. Evaluating the isometry and derivative products on each number sector gives the two operator identities. Any input entanglement between the local probe, the hidden probes and controller memory is allowed.

The second identity bounds a new hidden-parameter tangent increment. In a concatenation with arbitrary intermediate control isometries, the first identity cancels its cross term with the preceding tangent. Since $`\|N_{\rm rest}\|=n-1`$, the full hidden-parameter tangent has squared norm at most $`(n-1)t/\gamma`$, using $`1-e^{-\gamma\delta}\le\gamma\delta`$. The same factorized dilation leaves the measured port coherent over each interval and retains it for all later controls.

For the local parameter, use the scalar phase that centers the generator at $`n_j-I/2`$. The Duhamel bound in the joint probe-and-field dilation gives local derivative norm at most $`\delta/2`$ per interval since $`\|n_j-I/2\|=1/2`$. Centering only changes a global phase. Telescoping along all intervals and parameter-independent controls therefore gives a total local derivative norm of at most $`t/2`$. Both bounds use the same purification, with a phase for the local signal and a separate phase on hidden output flags. The tangent on $`\nu=\mu=\omega`$ is the sum of these two tangents. Its squared norm times four gives the stated QFI bound.

The interval proof permits unrestricted coherent control between any time slices, including processing that interferes different times of the *retained local* field. Continuous access in the Markov model is the limit of these causal time-slice dilations. As in the counting case, the uniform angle bound survives trace-norm limits. Independent vacuum inputs are part of the channel model. Returning emitted light as a new input bath would modify that model.

## Spatial coherence and phase reference

A single homodyne receiver on the balanced mode uses a shared optical quadrature across all $`n`$ emission paths. Equivalently, $`n`$ phase-locked local homodyne receivers can measure each corresponding quadrature and sum the classical currents with weights $`1/\sqrt{n}`$. These quadratures commute across paths. A real orthogonal mode rotation maps their measurement to measurements of the balanced quadrature and the orthogonal quadratures. Forgetting the latter outcomes leaves the same marginal instrument and the same feedback whenever only the sum is used. This implementation uses all $`n`$ local ports and their phase references. The one-local-port bound concerns access to a single physical port; the counting bound concerns arrival records without a displacement field.

The purified-tangent argument is related to adaptive channel-extension bounds for Markov metrology. Here the recorded jump phase and its cancellation are evaluated for this specific detector instrument. [Demkowicz-Dobrzański, Czajkowski, and Sekatski, 2017](https://doi.org/10.1103/PhysRevX.7.041009)

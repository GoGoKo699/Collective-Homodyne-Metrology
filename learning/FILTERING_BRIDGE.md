# From quantum filtering to collective metrology

The educational anchor is **Luc Bouten, Ramon van Handel and Matthew R. James, _A Discrete Invitation to Quantum Filtering and Feedback Control_**, SIAM Review **51**, 239–316 (2009). The locators below refer to the publicly accessible **arXiv v4, 5 December 2006**. [Open PDF](https://arxiv.org/pdf/math/0606118) · [Journal record](https://doi.org/10.1137/060671504)

| Read in the anchor | Use it here |
| --- | --- |
| [§2.4, photon counting and field quadratures, PDF pp. 12–14](https://arxiv.org/pdf/math/0606118#page=12) | Identify the field observable behind each record. The same system–field interaction admits a number measurement or a phase-sensitive quadrature measurement. |
| [§5.2, homodyne detection, PDF pp. 33–35](https://arxiv.org/pdf/math/0606118#page=33) | Lemmas 5.7–5.8 connect the conditional quadrature mean and the centered observation increment to the filter. |
| [§5.3, photodetection, PDF pp. 35–37](https://arxiv.org/pdf/math/0606118#page=35) | Lemmas 5.9–5.10 identify the predicted count rate and the centered count increment. |
| [§5.4, using the filtering equations, PDF p. 37 onward](https://arxiv.org/pdf/math/0606118#page=37) | Interpret conditional expectations as ordinary stochastic functions of the measured history and write them using the conditional state. |
| [§7.2, closed-loop control, PDF p. 51 onward](https://arxiv.org/pdf/math/0606118#page=51) | Distinguish a control chosen from the available record from one that would require a future outcome. Read the current-increment feedback below as measurement followed by a kick within an ideal time step. |

## Match the language of the two accounts

The anchor writes $`\pi_l(X)`$ for a conditional expectation of an observable at discrete time $`l`$. Here its state-based counterpart is $`\mathrm{Tr}(\rho_t X)`$, with $`\rho_t`$ conditioned on the accessible record. The anchor's time increment $`\lambda^2`$ plays the role of $`dt`$. Its leading emission coefficient $`M^+`$ becomes a monitored decay operator $`L`$, including the square root of the decay rate. The project uses $`Q`$ and $`B`$ for the Hermitian quadratures of the balanced jump. The anchor uses $`X`$ as a generic observable.

In the homodyne branch the integrated current $`Y`$ has increment

```math
dY_t=\mathrm{Tr}[\rho_t(L+L^\dagger)]\,dt+dW_t .
```

The innovation $`dW_t`$ has variance $`dt`$. The $`dt`$-order conditional mean and the $`\sqrt{dt}`$-order fluctuation enter the feedback expansion in different ways. With $`L=c_0=Q+iB`$, the postmeasurement kick $`\exp(-iB\,dY_t)`$ changes the first-order stochastic operator from $`c_0`$ to $`Q`$. Products of the same current increment also produce a deterministic drift correction. The [feedback derivation](../science/feedback-code.md) carries both terms through the averaged dynamics. The [worked example](WORKED_EXAMPLE.md) factors out $`\sqrt{\gamma}`$ from both quadratures.

In the counting branch let $`K_t`$ be the sum of all detector counts. Passive spatial mixing is a unitary change of basis among the jump operators $`L_\mu`$. Their joint intensity operator stays $`\sum_\mu L_\mu^\dagger L_\mu=\gamma N`$, where $`N`$ is the excitation number and the frequency multiplies $`N`$. The conditional prediction for the total count increment is $`\gamma\mathrm{Tr}(\rho_t N)\,dt`$. In a dilation, the project assigns a separate phase to each count flag to cancel the corresponding predictable part of the *parameter derivative*. The martingale analogy explains the subtraction. The operator calculation in the [counting converse](../science/counting-converse.md) proves the bound for adaptive controls and a terminal quantum memory.

In the [finite-bin receiver](../science/bin-homodyne.md), the quadrature samples are weighted by the nominal photon waveform and combined into a scalar available at the boundary. The controller uses that scalar to shift the phase of the logical qubit. The displacement identity in the exact bin proof makes the link to the anchor's order of measurement and control.

## Follow the steps supplied by this project

1. Form one balanced spatial mode with coefficient $`1/\sqrt n`$ on each local output. Keep the other $`n-1`$ modes in the residual error set. Their squared operators still account for the original total decay when combined with the balanced mode.
2. Apply the measured current to the conjugate system quadrature. The residual errors now comprise one Hermitian operator and the unobserved lowering modes. The [two-emitter example](WORKED_EXAMPLE.md) shows why two distinct logical branches give the same error Gram matrix.
3. Compress $`N`$ to the corrected code. Its two different logical expectations supply a relative phase. Use the [physical model](../science/feedback-code.md#model-and-claim) for the resource accounting and the [efficiency and cadence analysis](../science/efficiency-and-cadence.md) to see where the perfect-monitoring, fast-recovery assumptions enter.

The anchor provides the measurement, innovation and feedback language. Spatial-mode selection, the code's Gram calculation, the retained logical phase and the adaptive counting bound are project-specific derivations.

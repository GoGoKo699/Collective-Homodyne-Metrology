# Collective Homodyne Metrology

Can a single measured bath mode preserve Heisenberg scaling when every probe relaxes independently? For a common frequency and independent amplitude damping, a single **balanced collective homodyne mode** suffices with zero-delay feedback and fast quantum error correction. Undisplaced photon counting obeys a linear-in-probe-count bound even when every spatial output is counted. A second protocol uses one temporally matched homodyne value per exposure bin and applies control at bin boundaries.

| Receiver and controls | Local Fisher information |
| --- | --- |
| One balanced homodyne mode, ideal current feedback and fast recovery | An explicit code attains $`n^2t^2/16`$. |
| One homodyne value per bin, endpoint control and one auxiliary qubit per probe | At fixed exposure and decay rate, spacing of order $`1/n`$ retains quadratic information. |
| Time-local undisplaced counting, every output available | At most $`4nt/\gamma`$, with arbitrary causal probe control. |
| One fixed unmixed local bath port, available coherently | At most $`(t+2\sqrt{(n-1)t/\gamma})^2`$. |

Here $`n`$ is the number of probes, $`\gamma`$ is their common Markovian decay rate, and $`t`$ is the exposure time. The single collective receiver needs phase-coherent collection from all $`n`$ ports. Its output is one current that drives local feedback. The code matches the residual jump statistics of two logical states while retaining an excitation gap of $`n/4`$.

At efficiency $`\eta<1`$, the optimal information is of order $`\min\{n^2T^2,nT/[\gamma(1-\eta)]\}`$ for total exposure $`T`$, even if the collected field can be kept coherent. At fixed $`T`$ and $`\gamma`$, quadratic information requires missed fraction $`1-\eta`$ of order $`1/n`$ or smaller.

The [finite-bin protocol](science/bin-homodyne.md) retains a fraction approaching $`e^{-29u/64}`$ of $`n^2T^2/16`$ when $`n\gamma^2Th\to u`$, where $`h`$ is the bin length. It processes every quadrature outcome with a phase on the logical qubit. For the original two-tag carrier in free bins, a hidden two-photon count instead forces $`1/n^2`$ spacing in the small-bin regime to keep Ramsey coherence. The bin protocol charges an auxiliary qubit per probe, the shared logical qubit and controlled endpoint operations. Both protocols supply phase-coherent optical collection and ideal gates.

## Science

- [Feedback and the code](science/feedback-code.md) constructs the tagged logical qubit, gives its recovery and readout, and proves leading-order optimality of its gap within the exact-code class.
- [Counting and local-port converses](science/counting-converse.md) bounds adaptive readout through the compensated jump process. The counting theorem allows instantaneous spatial mixing. Its model resolves arrival times and excludes coherent interference between different temporal modes and displacement by a reference.
- [Efficiency and recovery spacing](science/efficiency-and-cadence.md) quantifies the loss of information with detector inefficiency and gives a sufficient finite recovery cadence. Analog feedback remains ideal.
- [One homodyne value per exposure bin](science/bin-homodyne.md) derives the exact binned Ramsey response and the hidden two-photon witness for the original carrier.
- [Related work](references/RELATED_WORK.md) credits earlier detected-error sensing, Markov feedback and adaptive channel bounds.

## Study and verify

Follow the [learning guide](learning/README.md) for a source bridge, 30 milestones and a worked example. Run the [verification suite](verification/README.md) for small-system code, detector-loss, counting-gauge and finite-bin checks.

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

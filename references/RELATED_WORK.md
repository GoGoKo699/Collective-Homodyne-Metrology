# Related work

## Continuous detection and feedback

[Wiseman and Milburn](https://doi.org/10.1103/PhysRevLett.70.548) derive the Markov feedback generator for a measured output, including the changed dissipator and Hamiltonian drift used here. [Bouten, van Handel and James](https://doi.org/10.1137/060671504) develop the quadrature and counting filters and causal control in a discrete-time framework. [Ahn, Wiseman and Milburn](https://doi.org/10.1103/PhysRevA.67.052310) explain how continuous detection can relax error-correction conditions for a memory. Here the homodyne feedback changes one of the jumps, and a code handles both that changed jump and the remaining inaccessible jumps.

## Detected noise in metrology

[Gefen, Herrera-Martí and Retzker](https://doi.org/10.1103/PhysRevA.93.032133) show why direct detection cannot exactly correct a single-qubit longitudinal relaxation signal under their correction conditions. Their Section V recovers longitudinal sensitivity through a phase-sensitive receiver on one probe and uses two spatially mixed outputs to sense a differential two-probe frequency. Their single-detector array discussion concerns a transverse signal. The contribution here is an extensive *common-frequency* gap under access to a single normalized spatial output mode, with all orthogonal modes left inaccessible. The photon-counting converse bounds the full adaptive Fisher information, including partial or imperfect correction.

[Albarelli et al.](https://doi.org/10.22331/q-2018-12-03-110) recover Heisenberg scaling by environment monitoring for independent Pauli noise and analyze detection inefficiency. Their parallel dephasing model yields unitary-like state evolution conditioned on efficient count records. Each emission in the present amplitude-damping model lowers the same excitation that generates the signal. The corresponding counting record supports a compensating purification gauge and a linear information bound.

## Correctable signal and adaptive bounds

[Zhou et al.](https://doi.org/10.1038/s41467-017-02510-3) give the criterion for a fast quantum-error-correction code to preserve a signal outside the Lindblad span. The feedback-averaged model falls under this framework. The exact code here supplies the two matched probe marginals, the recovery syndromes and a leading-order optimal gap. [Demkowicz-Dobrzański, Czajkowski and Sekatski](https://doi.org/10.1103/PhysRevX.7.041009) develop the adaptive channel-extension technique used to convert vanishing first Kraus contraction into an additive bound. The gauge here is chosen using the accessible or inaccessible records of spontaneous emission, depending on the receiver being compared.

The comparisons concern local frequency information with independent vacuum baths and fixed signal and decay operators. A spectral filter, an optical delay network that interferes different emission times, or feedback with finite detector and actuator bandwidth changes the resource model.

# One homodyne value per exposure bin

Consider the same independent amplitude damping and common frequency as in the [continuous-feedback model](feedback-code.md). Let $`T=Mh`$ be the total exposure in $`M`$ equal bins of length $`h`$. Work in a frame set by the nominal frequency and write $`\omega`$ for the remaining frequency. The observable is local Fisher information at $`\omega=0`$.

The protocol uses a balanced spatial mode, one real quadrature value per bin, one noiseless logical qubit and one noiseless auxiliary qubit per probe. It applies all probe operations at bin boundaries. The quadrature uses a fixed temporal weighting that depends on the calibrated decay rate. As in the continuous-feedback model, the optical collection is ideal and preparation, controls and readout are supplied outside the exposure budget.

For fixed $`\gamma,T>0`$ and $`n\gamma^2Th\to u<\infty`$ as $`n\to\infty`$, the terminal binary Ramsey measurement gives

```math
\frac{F(0)}{n^2T^2/16}\longrightarrow \exp(-29u/64).
```

Thus a spacing of order $`n^{-1}`$ suffices for this protocol. A single-bin photon-count witness below shows that the original two-tag carrier loses Ramsey coherence faster under free bins, despite its equal one-photon intensities. The two constructions use different amounts of noiseless quantum storage.

## The instrument and endpoint operations

Within a free bin, let $`p=1-e^{-\gamma h}`$ and $`z=e^{-(\gamma/2+i\omega)h}`$. The exact single-emitter vacuum isometry is

```math
\begin{aligned}
 |0\rangle &\mapsto |0\rangle|\mathrm{vac}\rangle,\\
 |1\rangle &\mapsto z|1\rangle|\mathrm{vac}\rangle+\sqrt p\,|0\rangle|1_{f_\omega}\rangle,\\
 f_\omega(s)&=\sqrt{\gamma/p}\,e^{-(\gamma/2+i\omega)s}\quad(0\le s\le h).
\end{aligned}
```

For the balanced spatial row, measure $`X=a+a^\dagger`$ in the nominal temporal mode $`f_0`$, with vacuum variance one. A homodyne current integrated against $`f_0`$ yields this scalar. Apply the following operations in every bin.

1. Use the logical qubit to prepare the probe and its auxiliary at each site in $`a_0=|+y,0\rangle`$ on logical branch A and in $`b_0=(\sqrt3|00\rangle+|11\rangle)/2`$ on branch B. Let all probes evolve freely and measure the balanced quadrature.
2. For outcome $`x`$, multiply branch A of the logical qubit by $`\exp(-i\sqrt{np}\,x/2)`$.
3. Apply fixed site unitaries controlled by the logical qubit. On branch A, map the orthonormal pair $`(a_0,a_1)`$ with $`a_1=i|-y,0\rangle`$ to a common reference pair $`(e_0,e_1)`$. On branch B, map $`(b_0,b_1)`$ with $`b_1=|0,1\rangle`$ to the same pair. Complete both maps to unitaries, trace out the site registers and prepare them for the next bin. The logical qubit stays coherent across bins.

Here $`|\pm y\rangle=(|0\rangle\pm i|1\rangle)/\sqrt2`$. The controlled site operations can be sequential with the same noiseless logical qubit. The protocol uses $`n`$ controlled preparations and $`n`$ controlled decoding operations per bin. All outcomes enter the terminal Ramsey experiment.

To calculate the effect of step 2, write $`D(\alpha)=\exp(\alpha a^\dagger-\bar\alpha a)`$. Imaginary displacement obeys $`D(-ic)=e^{-icX}`$ for real $`c`$. Hence on an $`X`$ measurement its outcome-dependent phase is exactly the phase applied to branch A in step 2. The spatial interferometer maps equal displacements $`\alpha=-i\sqrt p/2`$ of the $`n`$ individual $`f_0`$ modes into a displacement $`\sqrt n\alpha`$ of just the balanced mode. This identity is valid at detuned $`\omega`$ because the operation is on the fixed $`f_0`$ modes. After averaging over the measured quadrature, the off-diagonal element can therefore be calculated using the single-site displaced branches before any spatial mixing. Physically the receiver measures the quadrature and the controller applies a phase to the logical qubit.

## Exact Ramsey response

Set

```math
g=\langle f_0,f_\omega\rangle
=\frac{1}{p}\int_0^h \gamma e^{-\gamma s}e^{-i\omega s}\,ds,
\qquad E=e^{-p/8}.
```

For $`A`$ in the common reference basis, the vacuum components are $`((1+z)/2,\,i(z-1)/2)`$ and the $`f_\omega`$ components are $`(i\sqrt p/2,\,\sqrt p/2)`$. For $`B`$, their projections onto the same pair are $`((3+z)/4,\,0)`$ and $`(0,\,\sqrt p/2)`$. Remaining branch B components have site states orthogonal to the entire recovered branch A. The displacement entries between vacuum and $`|1_{f_\omega}\rangle`$ are $`D_{00}=E`$, $`D_{01}=-\bar\alpha gE`$, $`D_{10}=\alpha\bar gE`$ and $`D_{11}=(1-|\alpha|^2|g|^2)E`$. They follow from the normally ordered exponential and include the part of $`f_\omega`$ orthogonal to $`f_0`$.

Let $`v`$ be the inner product of recovered branch B with displaced, recovered branch A. Contracting these vectors gives

```math
\frac{v(\omega)}{E}
=\frac{3+\bar z}{4}\left(\frac{1+z}{2}+\frac{pg}{4}\right)
+\frac{p(z-1)\bar g}{8}
+\frac{p}{4}\left(1-\frac{p|g|^2}{4}\right).
```

In particular, with $`r=\sqrt{1-p}`$ and $`\mu=p^{-1}\int_0^h s\gamma e^{-\gamma s}\,ds`$,

```math
\begin{aligned}
v(0)
&=\frac{e^{-p/8}}{16}\big[8(1+r)+3p(1+r)-p^2\big]
=1-\frac{29p^2}{128}+O(p^3),\\
v'(0)
&=-\frac{i e^{-p/8}}{16}\big[hr(4+p)+\mu p(5-r)\big].
\end{aligned}
```

The slope follows by differentiating $`z'(0)=-ihr`$ and $`g'(0)=-i\mu`$. Since $`0\le\mu\le h`$, the absolute phase slope is $`h(1+O(p))/4`$ as $`p\to0`$. At the level of amplitudes the displacement aligns the single-photon component of branch A with that of branch B after local decoding. The first visibility loss is quadratic in the decay probability.

The off-diagonal factor is $`v^n`$ per bin by the product instrument calculation. Repeated bins multiply it to $`v^{nM}`$. The equatorial Ramsey measurement in quadrature with the nominal phase has zero nominal mean and slope magnitude $`|v(0)|^{nM}nM |\partial_\omega\arg v(0)|`$. Its binary Fisher information is the square of that slope. In the stated large-array limit, $`nMp^2=n\gamma^2Th[1+O(\gamma h)]`$ and $`nMp^3\to0`$, giving the displayed result. The calculation uses the terminal qubit alone after applying the recorded phase.

## Two hidden photons distinguish the original carrier

Now use the [original tagged carrier](feedback-code.md#prepare-the-logical-qubit) in one free bin. Its probe marginals are the equal mixture of the two $`Y`$-polarized products (branch A) and the $`3:1`$ mixture of the empty and fully excited products (branch B). Let $`K`$ count photons in the unmeasured spatial modes in the exact vacuum dilation. This thought experiment measures only an inaccessible environment. At the nominal frequency the spatial projector for these modes is $`P=I-\mathbf 1\mathbf 1^{\mathsf T}/n`$. Both branches have $`\mathbb E K=p(n-1)/4`$, but their second factorial moments are

```math
\begin{aligned}
S_A:=p^{-2}\mathbb E_A[K(K-1)]&=\frac{(n-1)(n^2+3n-2)}{16n},\\
S_B:=p^{-2}\mathbb E_B[K(K-1)]&=\frac{(n-1)(n^2-2n+2)}{4n}.
\end{aligned}
```

For a derivation, the normally ordered photon-pair moment equals $`p^2\sum_{i\ne j,\,k\ne l}P_{ik}P_{jl}\langle\sigma_i^+\sigma_j^+\sigma_l^-\sigma_k^-\rangle`$. The single-site vacuum isometry gives the factor $`p^2`$, including when one raising and one lowering act at the same site. For branch A, the expectation is $`1/4,1/8,1/16`$ when the unordered index pairs overlap in two, one or zero sites. On branch B only the two-site overlap contributes, with expectation $`1/4`$. Put $`a=1-1/n`$ and $`b=-1/n`$. For each fixed ordered distinct pair $`(i,j)`$, the sums of projector weights across these three overlap classes are $`a^2+b^2`$, $`2(n-2)(ab+b^2)`$ and $`(n-2)(n-3)b^2`$. Substitution gives the two moments. At $`n=2`$ these moments coincide.

The total photon count has a third factorial moment at most $`(np)^3`$, by conditioning on initial excitation number. The hidden count has the same bound: total and hidden counts commute and the hidden count never exceeds the total. Consequently $`q_i:=\Pr_i(K\ge2)=p^2S_i/2+O((np)^3)`$ for each branch $`i`$. In the regime $`n\to\infty`$ and $`np\to0`$, the root fidelity of these two binary records obeys

```math
1-\left[\sqrt{q_Aq_B}+\sqrt{(1-q_A)(1-q_B)}\right]
=\frac{(np)^2}{64}\big(1+o(1)\big).
```

The trace norm of the accessible off-diagonal operator before endpoint processing is the root fidelity of the two hidden environment states. This is the purification-overlap characterization of fidelity, with the observed field included on the accessible side. Coarse graining the hidden environment to the above binary record can only increase its root fidelity. Further accessible trace-preserving decoding can only contract the off-diagonal trace norm. The one-bin bound thus applies even if the controller has coherent access to the balanced field at the end of the bin.

For repetitions that restore the same tagged branches and retain their Ramsey coherence on one logical qubit, the visibility bounds multiply. In the small-$`np`$ regime a nonvanishing visibility therefore requires $`M(np)^2=O(1)`$, or $`h=O((n^2\gamma^2T)^{-1})`$ at fixed positive $`\gamma,T`$. This is a restriction on the fixed carrier under free bins and branch-preserving recovery. Its hidden-count witness leaves open other codes, within-bin controls, and Fisher information obtained through records or other estimators.

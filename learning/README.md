# Learning route

[Scientific guide](../science/README.md) · [Examples to reproduce](../verification/README.md)

## Reading bridge

Use [Géza Tóth and Iagoba Apellaniz, Quantum metrology from a quantum information science perspective, version 4](https://arxiv.org/pdf/1405.4878).

- **2.2** — Read the two-component interference example for phase amplification by a macroscopic excitation gap.
- **4.1–4.3** — Relate binary readout probabilities, pure-state generator variance and a measurement chosen at a local operating point.

The standard two-component sensor accumulates a larger relative phase when more spins participate. Here the unknown initial angle makes a difference in total excitation unusable. Place equal numbers of excitations at different times instead. Their temporal separation gives a quadratic frequency response. The review explains how to read that response locally. The new issue is proving that irregular reset patterns cannot be exploited by a better entangled input.

## Background and preliminaries

The first 11 milestones build the language of the experiment. The remaining 19 follow its argument through the operational conclusion. Each step builds on the preceding one unless earlier steps are listed separately.

### M01 · What parameter is the receiver seeking?

The frequency is the common mean advance per tick before phase noise. Its local variation is the signal.

Starting point · [2.2](https://arxiv.org/pdf/1405.4878) · [Which phase histories the probes can see](../science/model.md)

### M02 · How can a spin reveal phase?

Coherence between ground and excited states rotates, which changes the probabilities of a transverse measurement.

Builds on M01 · [2.2](https://arxiv.org/pdf/1405.4878) · [Which phase histories the probes can see](../science/model.md)

### M03 · What does a two-pattern probe amplify?

The difference of their generator eigenvalues determines the rotation speed of an effective two-level system.

Builds on M02 · [2.2](https://arxiv.org/pdf/1405.4878) · [Which phase histories the probes can see](../science/model.md)

### M04 · Which phase is unobservable?

A uniform initial phase erases coherence between different total occupations.

Builds on M02, M03 · [2.2](https://arxiv.org/pdf/1405.4878) · [Which phase histories the probes can see](../science/model.md)

### M05 · Why can equal populations sense frequency?

Placing excitations at different times changes their position-weighted sum while preserving their number.

Builds on M04 · [2.2](https://arxiv.org/pdf/1405.4878) · [Which phase histories the probes can see](../science/model.md)

### M06 · How is local information evaluated?

Square the probability derivatives and divide by the corresponding probabilities before summing over outcomes.

Builds on M05 · [4.1–4.3](https://arxiv.org/pdf/1405.4878) · [Which phase histories the probes can see](../science/model.md)

### M07 · What makes a readout local?

Choosing a perpendicular axis can use the nominal operating frequency. This need not locate a global fringe.

Builds on M02, M06 · [4.1–4.3](https://arxiv.org/pdf/1405.4878) · [Which phase histories the probes can see](../science/model.md)

### M08 · How do independent outcomes combine?

The score of each trial has zero mean, so the information of independent blocks adds.

Builds on M07 · [4.1–4.3](https://arxiv.org/pdf/1405.4878) · [Which phase histories the probes can see](../science/model.md)

### M09 · What upper bound comes from a purification?

Every physical measurement remains possible on the larger pure state by ignoring its extra registers.

Builds on M08 · [4.1–4.3](https://arxiv.org/pdf/1405.4878) · [Which phase histories the probes can see](../science/model.md)

### M10 · How does the generator enter?

For a pure phase family the information is four times its variance. A second moment gives an upper bound.

Builds on M09 · [4.1–4.3](https://arxiv.org/pdf/1405.4878) · [Which phase histories the probes can see](../science/model.md)

### M11 · Which two arguments must meet?

A realizable transverse readout provides a lower bound. An environment calculation must bound every entangled input.

Builds on M05, M07, M08, M09, M10 · [4.1–4.3](https://arxiv.org/pdf/1405.4878) · [Which phase histories the probes can see](../science/model.md)

## Narrative and innovation

### M12 · What are the two increment laws?

Match the chance of keeping phase under resets to the first Gaussian Fourier coefficient.

Builds on M11 · [Which phase histories the probes can see](../science/model.md)

### M13 · Which occupation sees one increment?

All later excited sites pick up that increment. Their number is a suffix count.

Builds on M12 · [Which phase histories the probes can see](../science/model.md)

### M14 · Why do small experiments agree?

A difference between equal-weight strings on three sites moves at most one excitation. No larger harmonic appears.

Builds on M04, M12, M13 · [Which phase histories the probes can see](../science/model.md)

### M15 · What first breaks the agreement?

Two early versus two late occupations generate a harmonic of magnitude two, where the noise laws differ.

Builds on M14 · [Which phase histories the probes can see](../science/model.md)

### M16 · What is the response of opposite halves?

The suffix differences form a triangle with area b². This is the effective rotation speed.

Builds on M15 · [Which phase histories the probes can see](../science/model.md)

### M17 · How much coherence survives?

Count nonzero differences for resets and sum squared differences for Gaussian noise.

Builds on M12, M16 · [Which phase histories the probes can see](../science/model.md)

### M18 · How does the receiver read one block?

Measure perpendicular to the nominal Bloch direction and convert the two derivatives into information.

Builds on M06, M07, M17 · [Which phase histories the probes can see](../science/model.md)

### M19 · Why do separated blocks factor?

The common phase cancels in each equal-weight block, leaving dependence on disjoint independent increments.

Builds on M18 · [Which phase histories the probes can see](../science/model.md)

### M20 · What determines the useful length?

Keep one block's visibility bounded away from zero. The two laws select inverse-linear and inverse-cube-root lengths, capped by n.

Builds on M08, M17, M18, M19 · [Which phase histories the probes can see](../science/model.md)

### M21 · Where does the absolute ceiling come from?

The largest difference of position sums is quadratic, so even the noiseless information is at most quartic.

Builds on M20 · [Predicting the generator from sparse cuts](../science/proof.md)

### M22 · Why does Gaussian revelation work?

If all unwrapped increments were known, a parameter-independent simulation could generate the system. Their classical information bounds its sensitivity.

Builds on M21 · [Predicting the generator from sparse cuts](../science/proof.md)

### M23 · Why change tactics for resets?

Observing a noise-free increment could disclose the exact parameter. A sparse dephasing record avoids that singular experiment.

Builds on M22 · [Predicting the generator from sparse cuts](../science/proof.md)

### M24 · What does the environment record?

It learns the total and selected suffix counts. A partial trace implements exactly the coherence selection rule.

Builds on M13, M23 · [Predicting the generator from sparse cuts](../science/proof.md)

### M25 · What freedom remains in the purification?

A phase depending only on the inaccessible record leaves the observed state unchanged.

Builds on M24 · [Predicting the generator from sparse cuts](../science/proof.md)

### M26 · How is a prediction formed?

Use the nearest stored suffix to the right and rescale the current innovation by its observation probability.

Builds on M24, M25 · [Predicting the generator from sparse cuts](../science/proof.md)

### M27 · Why do the errors add in variance?

Conditional on previously processed cuts, the current Bernoulli correction removes the entire mean error.

Builds on M26 · [Predicting the generator from sparse cuts](../science/proof.md)

### M28 · How large are innovations?

Suffix counts change by at most one per site. The geometric second moment controls squared distances to the next observation.

Builds on M27 · [Predicting the generator from sparse cuts](../science/proof.md)

### M29 · What bounds all possible probes?

The prediction error estimate holds separately for every computational string, so averaging over any coherent preparation preserves the bound.

Builds on M09, M10, M25, M27, M28 · [Predicting the generator from sparse cuts](../science/proof.md)

### M30 · Why can matching coherence times mislead?

Combining the two upper bounds with the two block choices shows a diverging local advantage despite identical three-slot experiments.

Builds on M14, M20, M21, M22, M29 · [Predicting the generator from sparse cuts](../science/proof.md)

<a name="unambiguous-frequency"></a>

## Frequency without a prior interval

Why can a long block have high local information and still fail globally? Take block half-length four.

**Solution.** A phase multiplier 16 makes frequencies separated by π/8 identical. The one-slot separation fixes a coarse angle, and blocks of half-lengths two and four refine it without discarding that information.

[Full argument](../science/unambiguous-frequency.md) · [Check the calculation](../verification/check_unambiguous_frequency.py)

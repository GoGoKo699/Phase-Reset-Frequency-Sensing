# Which phase histories the probes can see

## Experiment

Use n qubits indexed from zero, one per tick. Prepare any joint state, with an arbitrary untouched reference if desired. Qubit t receives the unitary with diagonal entries 1 and exp(iφ_t). No intervening controls or information about the phase trajectory are supplied. The receiver may measure everything jointly after the train. The initial phase is uniform. Subsequent increments are the unknown constant frequency ω plus independent noise, all angles understood modulo a full turn.

- Reset noise is zero with probability 1−p and uniform otherwise. Adding a uniform increment produces a fresh phase independent of the past.
- Gaussian noise is centered with variance κ=−2 log(1−p) before wrapping.

The noise law and p are known. We maximize local quantum Fisher information over inputs at a fixed operating point. This permits a measurement tuned to that point. With n ≥ 2 and 0 < p ≤ 1/2, the constants below can be chosen independently of both.

## Why even three arbitrary slots agree

For a computational string x write S_j(x) for its occupation from j to the end, including j. A matrix entry between x and y vanishes on averaging unless their total occupations agree. Otherwise the multiplier from increment j has harmonic

```math
k_j=S_j(x)-S_j(y),\qquad j=1,\ldots,n-1.
```

The deterministic factor is exp(iω times the sum of these harmonics). At a nonzero harmonic the reset multiplier is 1−p and the Gaussian multiplier is (1−p) raised to the squared harmonic. At zero both equal one. On three selected slots, equal occupations allow at most one excitation to move. Every harmonic is 0 or ±1. The complete reduced channels therefore coincide, including on inputs entangled with a reference. Here the reduced experiment means using only the chosen slots, with other sites in fixed ground states.

## Opposite half blocks

Take a block of length 2b. In equal coherent superposition put b excitations on its left half or its right half. The common initial phase cancels. The absolute suffix differences on internal increments are

```math
1,2,\ldots,b-1,b,b-1,\ldots,2,1.
```

Their sum is b². The two possible strings form a logical qubit whose equatorial Bloch vector rotates at speed b². Its length is

```math
v_R=(1-p)^{2b-1},\qquad v_G=(1-p)^{(2b^3+b)/3}.
```

Measuring perpendicular to the Bloch vector at the operating point gives probabilities one half with opposite derivatives of magnitude b²v/2. The classical Fisher information is b⁴v².

Use disjoint blocks and leave any spare ticks in the ground state. Each block depends only on its internal increments, so their outputs factor despite correlations in the original phase. There are at least n/(4b) full blocks when 2b ≤ n. For resets choose b as the larger of one and the floor of min(n,1/p)/2. For Gaussian noise do the same with min(n,p^(−1/3)). Both visibilities stay bounded below by a positive absolute constant since −log(1−p) ≤ 2p. These choices deliver the two claimed orders from below.

Next · [Predicting the generator from sparse cuts](proof.md) · [Sources](../references/README.md)

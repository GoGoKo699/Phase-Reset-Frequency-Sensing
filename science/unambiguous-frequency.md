# Frequency without a prior interval

Keep the [parallel train model](model.md), with known p in (0,1/2] and n ≥ 2. Let B be min(n,1/p) for resets and min(n,p to power −1/3) for Gaussian drift. Under circular loss 2−2cos of the frequency error, the minimax expected loss is

```math
\Theta\big(1/(nB^3)\big)
```

uniformly over both resources. The information advantage therefore survives a frequency initially unknown over the whole circle.

## A scale ladder with independent observations

The block with b excitations on either the early or late half of 2b slots reads angle b²ω. Its contrast is at least a universal positive constant for b ≤ B by the [suffix calculation](model.md). Use half-lengths 1,2,4,…,2 to power J. The resulting angle frequencies increase by four. All probes and measurement axes are fixed before exposure. Adjacent blocks use independent internal increments and are insensitive to the phase at their start.

At each scale average r signs along X and r along Y, then take the argument of the measured vector. Set a zero vector to angle zero. For a fixed α = π/10, Hoeffding's inequality on the two components gives probability at most C exp(−cr) of angular error above α. Indeed an error of that size requires vector error at least the true length times sin α. The expected squared angular error is O(1/r), using the Lipschitz bound on the ball of half the true length and the same concentration outside it.

Initialize with the lowest angle. At level j choose the lift of the new angle divided by 4 to power j nearest to the preceding estimate on the circle. As long as all angle errors are at most α this lift has the true local error divided by the frequency, since 5α < π. If the first failure occurs at j, all later displacements are still bounded by half the spacings of their grids. The final squared error is then at most C times 16 to power −j, also for j = 0.

## Allocate a hard number of probes

Put b = 2 to power J and R = n/b. At level j below J take the ceiling of A times (J−j+ln R) samples per axis. Choose A sufficiently large that the above exponential bound is at most C times 32 to power j−J divided by R. Costs in ticks sum to at most C₁ b(1+ln R) because each sample uses twice its half-length. Choose b the largest power of two at most B/C₂ for a fixed sufficiently large C₂. Then R ≥ C₂ and the coarse cost fits half the train. Use the remaining slots at the top level, obtaining order R samples per axis. If B < C₂ use the elementary b = 1 measurement alone, with arbitrary output for n < 4. Constants absorb this bounded range of B.

Weighting each possible first coarse failure by its squared loss gives a geometric sum of order 1/(Rb⁴). On coarse success at the top, angle estimation costs this same order even including a possible top-level failure, by the exponential tail. This is the [multiscale phase estimation principle](https://arxiv.org/abs/0809.3308) with a quadratic frequency multiplier at linear slot cost.

## Converse

The [purification bounds](proof.md) give uniform quantum Fisher information at most CnB³. For any final measurement the Euclidean length of the square-root probability vector along a frequency interval of width h is at most h√(CnB³)/2, by differentiating in the parameter. Equivalently use the pure-state purification path for resets and the Gaussian shift experiment for Gaussian drift, taking the smaller bound with the generator range. Total variation is at most this length by Cauchy–Schwarz and contraction. Take h a small constant times 1/√(nB³). The two endpoint frequencies have testing error bounded away from zero. Rounding an estimate to the nearer endpoint charges at least a constant times h² on a wrong decision, proving the claim.

## Check the example

Run `python3 verification/check_unambiguous_frequency.py` from the repository root using Python 3.10 or later. The test enumerates suffix charges directly and checks phase recovery with worst-direction perturbations across the angular branch cut. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

[Overview](../README.md) · [Worked example](../learning/README.md#unambiguous-frequency) · [Code](../verification/check_unambiguous_frequency.py)

# Predicting the generator from sparse cuts

The deterministic generator on a basis string has eigenvalue

```math
G(x)=\sum_{t=0}^{n-1} t x_t=\sum_{j=1}^{n-1} S_j(x).
```

Its range is at most n²/2. The pure-state variance bound and parameter-independent averaging give information at most n⁴/4 in either model.

For the Gaussian model one could first sample the unwrapped increments with mean ω and variance κ, then generate the states by a parameter-independent procedure. No measurement on them has greater Fisher information than that classical sample, namely (n−1)/κ. Since κ is between 2p and 4p this completes the Gaussian upper bound. Revealing the entire reset trajectory would give singular information. We need a different purification there.

## A sparse record held only by the environment

Let B_j independently equal one with probability p for j from 1 to n−1. Conditioned on these indicators, averaging over uniform phases removes exactly those entries with different total weight or unequal S_j at an observed cut. The environment can implement this by copying the total weight and the selected suffix occupations to an orthogonal basis label along with B.

More explicitly, attach a superposition over B with amplitudes the square roots of the Bernoulli probabilities. For each x write the indicated record into a fresh register without changing x. Multiply by exp(iωG(x)). Tracing out the record gives precisely the reset channel, since two identical cut records preserve their corresponding coherence and distinct records kill it.

Any function g of that record can be subtracted from G by a phase on the environment without changing the output. The information in the physical output is bounded by that of the purification. Four times the generator variance is at most four times its second moment. For any pure input with arbitrary auxiliary system this yields the uniform bound

```math
F_Q \le 4\max_x \mathbb E_B\big[(G(x)-g)^2\big].
```

Indeed the computational string and cut labels are orthogonal, so that moment uses only the input's occupation probabilities. Purifying a mixed probe only increases the available systems.

## A predictor with orthogonal errors

Process indices in reverse order starting from the known S_n=0. Just before processing j let T_j be the latest observed value at a larger index, initially zero. Predict the contribution S_j by

```math
g_j=T_j+\frac{B_j}{p}(S_j-T_j).
```

When B_j vanishes only T_j is needed. Otherwise the current value is recorded and becomes the next predictor. Use g equal to the sum of these estimates.

Fix x. Conditional on all indicators already processed, the prediction error has mean zero and mean squared error

```math
\frac{1-p}{p}(S_j-T_j)^2.
```

Cross terms vanish by conditioning on the information just before the later prediction in this reverse scan. The suffix count changes by at most one per tick. Thus the absolute innovation is at most the distance to the next recorded index on the right, bounded by a geometric waiting time with success probability p, truncated at the known endpoint. Its second moment is at most (2−p)/p² by summing the geometric series. Consequently

```math
F_Q \le \frac{4(n-1)(1-p)(2-p)}{p^3}.
```

Taking the smaller of this and the range bound proves the reset law. The predictor only changes the description of a purification. An experimental receiver never observes the cuts. Omitting the correction term in g_j would leave systematic errors that can add coherently across the entire train.

[Which phase histories the probes can see](model.md) · [Reproduction](../verification/README.md) · [Sources](../references/README.md)

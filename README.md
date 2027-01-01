# Frequency sensing across hidden phase resets

Can two sources with identical coherence time support radically different frequency precision? Yes. Even the complete channels on every three selected qubits can agree while the optimal local information about a common frequency differs by a diverging factor.

At n successive ticks a qubit receives the current phase. The phase starts uniformly, with a fixed unknown drift per step. In one model the phase resets uniformly with probability p on each step. In the other a Gaussian increment has variance −2 log(1−p). Take n at least two and 0 < p ≤ 1/2.

| Known noise law | Optimal quantum Fisher information, up to constants |
| --- | --- |
| Uniform resets | n min(n, 1/p)³ |
| Gaussian drift | n min(n³, 1/p) |

For long trains with np at least one, resets permit an advantage of order p⁻² over the matched Gaussian model. Opposite excitation patterns on adjacent halves of a block attain both orders with different block lengths. The result concerns local frequency estimation with a designed parallel probe. It does not resolve global frequency aliases.

[Which phase histories the probes can see](science/model.md) · [Predicting the generator from sparse cuts](science/proof.md) · [Scientific guide](science/README.md) · [30 learning milestones](learning/README.md) · [Sources](references/README.md)

Run `python3 verification/check.py` at the repository root. See the [finite checks](verification/README.md) for requirements and expected output.

## Frequency without a prior interval

A multiscale receiver attains the inverse local information orders in worst-case circular risk over the entire frequency circle for both hidden resets and matched Gaussian drift.

[Derivation and scope](science/unambiguous-frequency.md) · [Worked example](learning/README.md#unambiguous-frequency) · [Finite check](verification/check_unambiguous_frequency.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

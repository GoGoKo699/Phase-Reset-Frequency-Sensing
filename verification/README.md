# Finite checks

At the root, use Python 3.11 or later with assertions enabled. The script uses only the standard library.

```bash
python3 verification/check.py
```

Expected output

```text
Prediction moments verified for n = 2 to 7.
Block contrasts and frequencies verified through twelve slots.
```

The calculation sums over every hidden cut pattern at p=1/8 and p=1/2. It compares the predictor to the original position-weighted generator for every binary string through length seven. It independently counts surviving coherences and compares the Gaussian squared harmonics to their cubic expression. Finite sums cannot establish the optimized information bound.

[Script](check.py) · [Analytical argument](../science/README.md)

## Frequency without a prior interval

[Proof](../science/unambiguous-frequency.md)

Run `python3 verification/check_unambiguous_frequency.py` from the repository root using Python 3.10 or later. The test enumerates suffix charges directly and checks phase recovery with worst-direction perturbations across the angular branch cut. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

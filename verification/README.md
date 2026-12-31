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

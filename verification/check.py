"""Compute visibility from cut records and audit the predictor on every small word."""
from itertools import product
from math import isclose


def law(cuts, p):
    return p**sum(cuts)*(1-p)**(len(cuts)-sum(cuts))


def estimate(x, cuts, p):
    last = total = 0
    for j in range(len(x)-1, 0, -1):
        total += last
        if cuts[j-1]:
            current = sum(x[j:])
            total += (current-last)/p
            last = current
    return total


for p in [.125, .5]:
    for n in range(2, 8):
        outcomes = list(product([0, 1], repeat=n-1))
        for x in product([0, 1], repeat=n):
            g = sum(j*v for j, v in enumerate(x))
            terms = [(law(b, p), estimate(x, b, p)-g) for b in outcomes]
            assert abs(sum(w*e for w, e in terms)) < 1e-12
            assert sum(w*e*e for w, e in terms) <= (n-1)*(1-p)*(2-p)/p**3
    for b in range(1, 7):
        x = [1]*b + [0]*b
        y = x[::-1]
        h = [sum(x[j:])-sum(y[j:]) for j in range(1, 2*b)]
        vr = sum(law(c, p) for c in product([0, 1], repeat=len(h))
                 if all(u*v == 0 for u, v in zip(c, h)))
        assert isclose(vr, (1-p)**(2*b-1), abs_tol=1e-14)
        assert abs(sum(h)) == b*b
        assert 3*sum(t*t for t in h) == 2*b**3+b
print("Prediction moments verified for n = 2 to 7.")
print("Block contrasts and frequencies verified through twelve slots.")

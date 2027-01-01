"""The test enumerates suffix charges directly and checks phase recovery with worst-direction perturbations across the angular branch cut."""
from math import pi, remainder
from itertools import product

def wrap(x):
    return remainder(x, 2*pi)

for b in (1, 2, 4, 8, 16):
    delta = [-1]*b+[1]*b
    h = [sum(delta[j:]) for j in range(1, 2*b)]
    assert sum(h) == b*b
    assert sum(x*x for x in h) == (2*b**3+b)//3
for w in (-pi, -3.13, -.2, 0., 2.35, pi):
    for signs in product((-1, 1), repeat=5):
        x = 0.
        for j, s in enumerate(signs):
            q = 4**j
            y = wrap(q*w+s*pi/10)
            x = wrap(x+wrap(y-q*x)/q)
            assert abs(wrap(x-w)) <= pi/10/q+1e-12
assert abs(wrap(16*pi/8)) < 1e-12
print("OK")

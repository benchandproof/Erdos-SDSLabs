"""Problem 1 — Minimum Value  (erdos.sdslabs.co/problems/1)

D(N) = minimum non-negative value of +-1 +-2 ... +-N.
Answer: sum of D(n) for n = 1 .. 19_216_812_112.

Run: python solve.py
"""

from itertools import product

N_MAX = 19_216_812_112


def d_bruteforce(n: int) -> int:
    """Try all 2^n sign choices. Only feasible for small n."""
    best = None
    for signs in product((1, -1), repeat=n):
        total = sum(s * k for s, k in zip(signs, range(1, n + 1)))
        if total >= 0 and (best is None or total < best):
            best = total
    return best


def d_closed_form(n: int) -> int:
    """D(n) = 1 if n = 1 or 2 (mod 4), else 0 — parity of n(n+1)/2."""
    return 1 if n % 4 in (1, 2) else 0


def sum_d(n_max: int) -> int:
    """Sum of D(1..n_max). Each block of 4 contributes 1+1+0+0 = 2."""
    blocks, rem = divmod(n_max, 4)
    return 2 * blocks + sum(d_closed_form(n) for n in range(4 * blocks + 1, n_max + 1))


if __name__ == "__main__":
    print("Verifying closed form against brute force for n = 1..20:")
    for n in range(1, 21):
        bf, cf = d_bruteforce(n), d_closed_form(n)
        assert bf == cf, f"mismatch at n={n}: brute={bf}, formula={cf}"
        print(f"  D({n:2d}) = {bf}")
    print("All 20 cases match.\n")

    answer = sum_d(N_MAX)
    print(f"D(1) + D(2) + ... + D({N_MAX:,}) = {answer:,}")
    assert answer == N_MAX // 2
    print(f"...which is exactly N/2. (N = 192.168.121.12 with the dots removed!)")

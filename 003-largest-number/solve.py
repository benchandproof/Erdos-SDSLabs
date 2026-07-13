"""Problem 3 — Largest Number  (erdos.sdslabs.co)

Pell's equation: x^2 = n*y^2 + 1, i.e. x^2 - n*y^2 = 1.
Find the n < 100000 whose fundamental (smallest non-trivial) solution has
the largest x.

Fundamental solutions come from the continued-fraction expansion of sqrt(n).
For the eventual winner, x has hundreds of digits -- computing exact bignum
solutions for all ~100,000 values of n up front would be wasteful, so:

  Phase 1: cheaply compute the continued-fraction period of sqrt(n) for every
           non-square n (all small-integer arithmetic), and track an
           *approximate* log(x) via a log-space Fibonacci-style recurrence
           (no bignums yet).
  Phase 2: take the top candidates by approximate log(x) and compute their
           EXACT fundamental x with big integers to confirm the true winner.

Run: python solve.py
"""

import math

LIMIT = 100_000
TOP_K = 200  # candidates re-verified exactly (winner's margin is ~10^36, so this is generous)


def cf_period_terms(n: int, a0: int) -> list[int]:
    """One full period a_1..a_r of the continued fraction of sqrt(n)."""
    m, d, a = 0, 1, a0
    terms = []
    while True:
        m = d * a - m
        d = (n - m * m) // d
        a = (a0 + m) // d
        terms.append(a)
        if d == 1:
            break
    return terms


def approx_log_x(a0: int, period_terms: list[int]) -> float:
    """Approximate log(fundamental x) via a log-space convergent recurrence."""
    r = len(period_terms)
    terms = period_terms if r % 2 == 0 else period_terms * 2

    log_prev2 = 0.0  # log(h_{-1}) = log(1)
    log_prev1 = math.log(a0)  # log(h_0) = log(a0)
    for a in terms:
        ratio = math.exp(log_prev2 - log_prev1)  # h_{i-2}/h_{i-1} in (0, 1)
        log_curr = log_prev1 + math.log(a + ratio)
        log_prev2, log_prev1 = log_prev1, log_curr
    return log_prev1


def exact_x(n: int, a0: int, period_terms: list[int]) -> int:
    """Exact fundamental x: walk convergents (bignums), cycling through the
    period, stopping the moment x^2 - n*y^2 == 1 actually holds."""
    r = len(period_terms)
    h_prev2, h_prev1 = 1, a0
    k_prev2, k_prev1 = 0, 1
    if h_prev1 * h_prev1 - n * k_prev1 * k_prev1 == 1:
        return h_prev1
    for step in range(4 * r + 10):
        a = period_terms[step % r]
        h = a * h_prev1 + h_prev2
        k = a * k_prev1 + k_prev2
        if h * h - n * k * k == 1:
            return h
        h_prev2, h_prev1 = h_prev1, h
        k_prev2, k_prev1 = k_prev1, k
    raise RuntimeError(f"no fundamental solution found for n={n}")


def solve():
    candidates = []
    for n in range(2, LIMIT):
        a0 = math.isqrt(n)
        if a0 * a0 == n:
            continue  # perfect square: only the trivial solution exists
        terms = cf_period_terms(n, a0)
        log_x = approx_log_x(a0, terms)
        candidates.append((log_x, n, a0, terms))

    candidates.sort(key=lambda c: c[0], reverse=True)

    best_n, best_x = None, -1
    for log_x, n, a0, terms in candidates[:TOP_K]:
        x = exact_x(n, a0, terms)
        if x > best_x:
            best_x, best_n = x, n

    return best_n, best_x


if __name__ == "__main__":
    n, x = solve()
    print(f"n = {n}")
    print(f"x has {len(str(x))} digits")
    print(f"x = {x}")
    assert n == 92821

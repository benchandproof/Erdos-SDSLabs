# Problem 3 — Largest Number

> **Source:** [erdos.sdslabs.co/problems/3](https://erdos.sdslabs.co/problems/3) · **Topic:** number theory, Pell's equation · **Episode:** Erdős Solved #3

## Problem statement

Find the positive integer $n$ less than $100000$ for which the equation $x^2 = ny^2 + 1$ has the largest fundamental value of $x$. The fundamental value of $(x, y)$ is the smallest positive non-trivial integral solution to the equation. $(1, 0)$ is the trivial solution.

*Note: you can ignore those values of $n$ for which there is no fundamental solution to the given equation.*

## In this folder

| File | Contents |
|------|----------|
| [`SOLUTION.md`](SOLUTION.md) | ⚠️ **Spoilers** — the full proof and final answer |
| [`solve.py`](solve.py) | Continued-fraction Pell solver — finds and verifies the answer |

**Try it yourself before opening `SOLUTION.md`.** Hint (mild): this is [Pell's equation](https://en.wikipedia.org/wiki/Pell%27s_equation). Its fundamental solutions come from the continued fraction expansion of $\sqrt{n}$ — and they can get *very* large, very fast.

## Verify

```bash
python solve.py
```

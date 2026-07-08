# Problem 1 — Minimum Value

> **Source:** [erdos.sdslabs.co/problems/1](https://erdos.sdslabs.co/problems/1) · **Topic:** number theory · **Episode:** Erdős Solved #1

## Problem statement

Let there be a set of $N$ natural numbers $1, 2, 3, 4 \ldots N$. We are allowed to insert a $+$ or $-$ sign in front of each number and add all the resultant numbers. The minimum non-negative value obtained is denoted as $D(N)$.

Find the value of:

$$D(1) + D(2) + \cdots + D(19216812112)$$

## In this folder

| File | Contents |
|------|----------|
| [`SOLUTION.md`](SOLUTION.md) | ⚠️ **Spoilers** — the full proof and final answer |
| [`solve.py`](solve.py) | Brute-force check for small $N$ + the closed-form computation |

**Try it yourself before opening `SOLUTION.md`.** Hint (mild): what happens to the sum's *parity* when you flip one sign?

## Verify

```bash
python solve.py
```

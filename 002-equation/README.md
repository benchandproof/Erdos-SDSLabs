# Problem 2 — Equation

> **Source:** [erdos.sdslabs.co/problems/2](https://erdos.sdslabs.co/problems/2) · **Topic:** algebra, number theory · **Episode:** Erdős Solved #2

## Problem statement

Let $x$ and $y$ be positive real numbers.

Using the equation

$$y^6 = x^6 + 8x^4 - 6x^2 + 8,$$

find the integral value of $3345x + 4321y^2$.

Your answer should not exceed $10^7$.

## In this folder

| File | Contents |
|------|----------|
| [`SOLUTION.md`](SOLUTION.md) | ⚠️ **Spoilers** — the full proof and final answer |
| [`solve.cpp`](solve.cpp) | C++ solution — computes and verifies the answer |

**Try it yourself before opening `SOLUTION.md`.** Hint (mild): substitute $a = x^2$, $b = y^2$ — the equation becomes a relation between $a^3$ and $b^3$. What does that tell you about where $b$ sits relative to $a$?

## Verify

```bash
g++ -O2 -std=c++17 solve.cpp -o solve
./solve
```

# Problem 4 — Palindromes

> **Source:** [erdos.sdslabs.co/problems/4](https://erdos.sdslabs.co/problems/4) · **Topic:** number theory, number bases · **Episode:** Erdős Solved #4

## Problem statement

Find the sum of numbers less than or equal to $1000000000$ which are palindromes in binary, octal as well as hexadecimal base.

## In this folder

| File | Contents |
|------|----------|
| [`SOLUTION.md`](SOLUTION.md) | ⚠️ **Spoilers** — the full proof and final answer |
| [`solve.py`](solve.py) | Generates candidates directly and verifies the answer |

**Try it yourself before opening `SOLUTION.md`.** Hint (mild): checking every number up to a billion, in three different bases, is not going to finish before the video does. Is there a way to only ever look at numbers that are *already* palindromes in one base?

## Verify

```bash
python solve.py
```

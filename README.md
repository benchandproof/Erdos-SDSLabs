# 🧠 Erdős Solved

Solutions, proofs, and code for every problem I solve from [erdos.sdslabs.co](https://erdos.sdslabs.co) on my YouTube channel **[Bench and Proof](https://www.youtube.com/@BenchandProof)**.

> *"My brain is open."* — Paul Erdős, showing up at your door, ready to do math.

---

## 🔍 Find a problem in 5 seconds

Every problem lives in its own folder right here at the top of the repo, named as:

```
<number>-<problem-name>/
```

So **Problem 1 ("Minimum Value")** is in [`001-minimum-value/`](001-minimum-value/) — the folder number always matches the problem number on the Erdős website.

**Or just use the index below** 👇 — click the folder link on the row you want.

## 📚 Problem Index

| # | Problem | Topic | Folder | Video |
|---|---------|-------|--------|-------|
| 1 | Minimum Value | Number theory, parity | [`001-minimum-value/`](001-minimum-value/) | *Episode 1 — coming soon* |
| 2 | Equation | Algebra, number theory | [`002-equation/`](002-equation/) | *Episode 2 — coming soon* |
| 3 | Largest Number | Number theory, Pell's equation | [`003-largest-number/`](003-largest-number/) | *Episode 3 — coming soon* |
| 4 | Palindromes | Number theory, number bases | [`004-palindromes/`](004-palindromes/) | *Episode 4 — coming soon* |

*(New rows are added as episodes are released.)*

## 📁 What's inside every problem folder

Each folder is self-contained — everything you need to understand and verify that one problem:

| File | What it is |
|------|-----------|
| `README.md` | The problem statement + quick links to everything else in the folder |
| `SOLUTION.md` | The full written proof, step by step — the video in text form |
| `solve.py` / `solve.cpp` | Runnable code that verifies the answer — Python or C++ depending on the problem |
| `assets/` | Images, diagrams, or extra files used in the video (only when needed) |

To verify a solution yourself:

```bash
cd 001-minimum-value
python solve.py
```

```bash
cd 002-equation
g++ -O2 -std=c++17 solve.cpp -o solve && ./solve
```

(Python solutions need no dependencies; C++ solutions need a C++17 compiler.)

## ⚠️ Spoiler policy

Each `README.md` contains **only the problem statement** — safe to read.
Open `SOLUTION.md` only when you're ready for the answer. Try the problem first; that's the whole point.

## 🎬 The series

Every episode: one problem on the bench, one real proof, no hand-waving.
The best solutions aren't computed — they're *seen*.

- ▶️ Watch: [youtube.com/@BenchandProof](https://www.youtube.com/@BenchandProof)
- 📸 Instagram: [instagram.com/benchandproof](https://www.instagram.com/benchandproof/)
- 🧩 Solve along: [erdos.sdslabs.co](https://erdos.sdslabs.co)
- 📈 Track my progress: [my Erdős profile](https://erdos.sdslabs.co/users/benchandproof) — every problem solved so far, live
- 💬 Found a cleaner proof? Open an issue or PR — the best proof wins, and I'll feature it in the next episode.

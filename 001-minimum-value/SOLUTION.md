# Solution — Problem 1: Minimum Value

> ⚠️ Full spoilers below. Final answer at the bottom.

## Step 1 — Play with small cases

Computing $D(N)$ by hand (or with [`solve.py`](solve.py)) for small $N$:

| $N$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|-----|---|---|---|---|---|---|---|---|---|----|
| $D(N)$ | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |

Examples: $1 + 2 - 3 = 0$ gives $D(3)=0$; and $1 - 2 - 3 + 4 + 5 - 6 - 7 + 8 = 0$ gives $D(8)=0$.

The pattern **1, 1, 0, 0** appears to repeat with period 4. Now we prove it.

## Step 2 — The key invariant: parity never changes

Start with all $+$ signs. The sum is

$$S = 1 + 2 + \cdots + N = \frac{N(N+1)}{2}.$$

Flipping the sign of any number $k$ changes the total by $-2k$ — an **even** amount. So every value reachable by choosing signs has **the same parity as $S$**.

Consequence:

- If $S$ is **odd**, the value $0$ (even) is unreachable, so $D(N) \ge 1$.
- If $S$ is **even**, $D(N)$ could be $0$ — but we must *construct* a zero to claim it.

## Step 3 — The construction: four in a row annihilate

For any four consecutive integers,

$$n - (n+1) - (n+2) + (n+3) = 0.$$

Using this $(+,-,-,+)$ gadget on blocks of four, handle each residue of $N \bmod 4$:

| $N \bmod 4$ | Parity of $S$ | Construction | $D(N)$ |
|:---:|:---:|---|:---:|
| $0$ | even | blocks of four: $(1-2-3+4) + (5-6-7+8) + \cdots = 0$ | $0$ |
| $3$ | even | $1 + 2 - 3 = 0$, then blocks of four | $0$ |
| $1$ | odd | $+1$, then blocks of four $(2-3-4+5)+\cdots = 1$ | $1$ |
| $2$ | odd | $-1 + 2 = 1$, then blocks of four | $1$ |

In the odd-$S$ cases the construction achieves $1$, and Step 2 says we can't do better. Hence:

$$D(N) = \begin{cases} 1 & N \equiv 1, 2 \pmod 4 \\ 0 & N \equiv 0, 3 \pmod 4 \end{cases}$$

## Step 4 — Collapse the sum

Each consecutive block of four values of $N$ contributes $1 + 1 + 0 + 0 = 2$ to the sum.

$N_{\max} = 19{,}216{,}812{,}112$ is divisible by 4 (last two digits: 12), so the range $1 \ldots N_{\max}$ splits into exactly

$$\frac{19216812112}{4} = 4{,}804{,}203{,}028 \text{ complete blocks},$$

each contributing 2:

$$\sum_{n=1}^{19216812112} D(n) = 2 \times 4{,}804{,}203{,}028 = \frac{N_{\max}}{2}.$$

## ✅ Answer

$$\boxed{9{,}608{,}406{,}056}$$

Exactly half of $19216812112$ — which, dots restored, is the IP address `192.168.121.12`. 🎉

**The takeaway:** hard problems fall to *invariants* — find the quantity that doesn't change (here, parity), and nineteen billion optimization problems collapse into one line of arithmetic.

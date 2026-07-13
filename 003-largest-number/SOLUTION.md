# Solution — Problem 3: Largest Number

> ⚠️ Full spoilers below. Final answer at the bottom.

## Step 1 — Recognize the equation

$$x^2 = ny^2 + 1 \quad\Longleftrightarrow\quad x^2 - ny^2 = 1.$$

This is **Pell's equation**. For any non-square positive integer $n$, it has infinitely many positive integer solutions, generated from one smallest one — the **fundamental solution**. (If $n$ is a perfect square, $x^2 - ny^2=(x-\sqrt n y)(x+\sqrt n y)=1$ forces $y=0, x=1$ — only the trivial solution, so those $n$ are correctly excluded by the problem's note.)

## Step 2 — Where fundamental solutions come from

The fundamental solution of $x^2 - ny^2 = 1$ is always one of the **convergents** of the continued fraction expansion of $\sqrt n$. This step unpacks exactly what that means, term by term.

### What a "tail" of the continued fraction is

Writing $\sqrt n$ as a continued fraction means repeatedly peeling off an integer part and inverting the remainder:

$$\sqrt n = a_0 + \frac{1}{t_1}, \qquad t_1 = a_1 + \frac{1}{t_2}, \qquad \ldots$$

$t_i$ (what's left after removing the first $i$ integer parts) is the **$i$-th complete quotient**, or "tail." The whole algorithm below is a fast way to track these tails using only integers — never touching an irrational number directly. It works because of a load-bearing fact: every tail can always be written as

$$t_i = \frac{\sqrt n + m_i}{d_i}$$

for *integers* $m_i, d_i$ (proved by induction below).

### Deriving the recurrence

**Base case:** $t_0 = \sqrt n$, matching the form with $m_0=0,\ d_0=1$.

**Integer part:** $a_i = \lfloor t_i \rfloor = \left\lfloor \frac{a_0+m_i}{d_i}\right\rfloor$ — since $0 \le \sqrt n - a_0 < 1$, swapping the irrational $\sqrt n$ for the integer $a_0$ inside the floor doesn't change the answer.

**Peeling off $a_i$ and inverting:**

$$t_{i+1} = \frac{1}{t_i - a_i} = \frac{1}{\frac{\sqrt n+m_i}{d_i}-a_i} = \frac{d_i}{\sqrt n - (a_id_i - m_i)}.$$

Let $m_{i+1} = a_id_i - m_i$, then rationalize the denominator:

$$t_{i+1} = \frac{d_i(\sqrt n + m_{i+1})}{n - m_{i+1}^2}.$$

Let $d_{i+1} = \frac{n-m_{i+1}^2}{d_i}$, giving $t_{i+1} = \frac{\sqrt n + m_{i+1}}{d_{i+1}}$ — same form, so the induction continues. This is the full recurrence:

$$\boxed{m_0=0,\ d_0=1,\ a_0=\lfloor\sqrt n\rfloor,\qquad m_{i+1}=d_ia_i-m_i,\quad d_{i+1}=\frac{n-m_{i+1}^2}{d_i},\quad a_{i+1}=\Big\lfloor\frac{a_0+m_{i+1}}{d_{i+1}}\Big\rfloor}$$

**Why $d_{i+1}$ always comes out a whole number** (the non-obvious part): since $m_{i+1}=a_id_i-m_i \equiv -m_i \pmod{d_i}$, we get $m_{i+1}^2 \equiv m_i^2 \pmod{d_i}$, so $n-m_{i+1}^2 \equiv n-m_i^2 \pmod{d_i}$. By induction $d_i$ already divides $n-m_i^2$ (true trivially at $d_0=1$), so it divides $n-m_{i+1}^2$ too — the integrality perpetuates itself forever.

### Worked example: $\sqrt{23}$, every term by hand

$n=23 \Rightarrow a_0 = \lfloor\sqrt{23}\rfloor = 4$ (since $4^2=16<23<25=5^2$).

| $i$ | $m_i$ | $d_i$ | $a_i$ |
|---|---|---|---|
| 0 | 0 | 1 | 4 |
| 1 | $1\cdot4-0=4$ | $\frac{23-16}{1}=7$ | $\lfloor\frac{4+4}{7}\rfloor=1$ |
| 2 | $7\cdot1-4=3$ | $\frac{23-9}{7}=2$ | $\lfloor\frac{4+3}{2}\rfloor=3$ |
| 3 | $2\cdot3-3=3$ | $\frac{23-9}{2}=7$ | $\lfloor\frac{4+3}{7}\rfloor=1$ |
| 4 | $7\cdot1-3=4$ | $\frac{23-16}{7}=1$ | $\lfloor\frac{4+4}{1}\rfloor=8$ — **$d_4=1$: period ends** |

So $\sqrt{23}=[4;\overline{1,3,1,8}]$, period length $r=4$. Two theorems confirm this looks right (not needed by the code, just a nice check): the block before the last term, $(1,3,1)$, is a **palindrome**, and the last term $a_r = 8 = 2a_0$.

### Convergents, and where the Pell equation actually triggers

Build $h_i = a_ih_{i-1}+h_{i-2}$ (start $h_{-1}=1,\ h_0=a_0$), same recurrence for $k_i$ (start $k_{-1}=0,\ k_0=1$):

| $i$ | $a_i$ | $h_i$ | $k_i$ | $h_i^2-23k_i^2$ |
|---|---|---|---|---|
| 0 | 4 | 4 | 1 | $16-23=-7$ |
| 1 | 1 | $1{\cdot}4{+}1=5$ | $1{\cdot}1{+}0=1$ | $25-23=2$ |
| 2 | 3 | $3{\cdot}5{+}4=19$ | $3{\cdot}1{+}1=4$ | $361-368=-7$ |
| 3 | 1 | $1{\cdot}19{+}5=24$ | $1{\cdot}4{+}1=5$ | $576-575=\mathbf{1}$ ✅ |
| 4 | 8 | $8{\cdot}24{+}19=211$ | $8{\cdot}5{+}4=44$ | $211^2-23\cdot44^2=-7$ |

$(x,y)=(24,5)$ is the fundamental solution to $x^2-23y^2=1$ — appearing at $i=3$, using only **3** of the period's 4 terms, *not* the full period (row $i=4$, the full period, gives $-7$, not $1$).

### The exact identity behind this

Comparing the last column to the $d$ sequence ($d_1{=}7,d_2{=}2,d_3{=}7,d_4{=}1$) reveals an identity:

$$h_i^2 - nk_i^2 = (-1)^{i+1}\,d_{i+1}$$

(Check: $i{=}0$: $(-1)^1{\cdot}7=-7$ ✓. $i{=}1$: $(-1)^2{\cdot}2=2$ ✓. $i{=}2$: $(-1)^3{\cdot}7=-7$ ✓. $i{=}3$: $(-1)^4{\cdot}1=1$ ✓.)

So $h_i^2-nk_i^2=1$ exactly when $d_{i+1}=1$ (only true at the end of a period: $i{+}1=r,2r,3r,\ldots$) **and** $i$ is odd:

- **Period $r$ even:** $i=r-1$ is odd → solved at the end of the first period, using $r-1$ terms (not $r$).
- **Period $r$ odd:** $i=r-1$ is even → that gives $-1$ instead (solves $x^2-ny^2=-1$, a different equation). Need $i=2r-1$, always odd → solved after $2r-1$ terms (not $2r$).

**Why the code doesn't use this formula directly:** getting the "$r-1$ vs $r$" and "$2r-1$ vs $2r$" off by one is exactly the kind of mistake that's easy to make (an early draft of this solution did, and failed a sanity check against the known $n=661$ answer). So [`solve.py`](solve.py) sidesteps the formula entirely — it walks convergents one at a time and directly tests $h_i^2-nk_i^2=1$ after each one, stopping the instant it's true. That can never be wrong, because it trusts the equation itself rather than an indexing convention.

## Step 3 — Why brute force (over $y$) is hopeless

You might try: for each $n$, increase $y=1,2,3,\ldots$ and check if $ny^2+1$ is a perfect square. This works for tiny $n$, but fundamental solutions can be **astronomically** large — for $n = 661$ (the famous Project Euler 66 answer, for the smaller range $n<1000$), the fundamental $x$ already has **38 digits**. Scaling the search up to $n < 100000$, the winner's $x$ turns out to have **724 digits**. No amount of brute-force `y`-incrementing gets anywhere near that.

## Step 4 — Why comparing 100,000 exact answers is also wasteful

Even using the continued-fraction method, computing the *exact* big-integer fundamental $x$ for **every** $n$ from 2 to 99999 just to compare sizes is overkill — many of these numbers would have hundreds of digits, and 100,000 rounds of huge bignum arithmetic adds up.

Instead: **compute an approximate size first, cheaply.** The convergent numerators satisfy $h_i = a_ih_{i-1}+h_{i-2}$ — so working in log-space,
$$\log h_i = \log h_{i-1} + \log\!\left(a_i + \frac{h_{i-2}}{h_{i-1}}\right),$$
which only needs ordinary floating-point numbers (no bignums) and tracks $\log(x)$ accurately for every $n$. Rank all $n$ by this approximate $\log(x)$, then compute the **exact** big-integer answer only for the small handful of top candidates — enough to confirm the true winner without floating-point risk.

## Step 5 — Run it

Doing exactly that across every non-square $n < 100000$:

- The winning candidate's approximate $\log_{10}(x) \approx 726.7$ — more than **36 orders of magnitude** ahead of the runner-up. There's no ambiguity from floating-point rounding; the gap is enormous.
- Computing its *exact* fundamental solution confirms: $x$ has **724 digits**.

## ✅ Answer

$$\boxed{n = 92821}$$

Its fundamental solution's $x$-value:

```
9138623307350640837938507246130056541284450249628186652711211526290141593088447074959889691586109808446586788487329855457947449359122812196406183471094085243300140113776722320673519989258197664615506581635543258793642137960637895993371068043922291726707457424732865511811603416709407607285667077345150397643032877987726841522351750655900253781916899660152174806370963781778224969807395941841736594668461346490187409918540644500596164105739747237839541686461147582701486262272823400803243678345216257264359841059899047944315969645240323636858831783554703663860186919961543958325467259751629633944639211198469786177829884186709831569216425531620090438319686256712276877552760998820897069126292769743115626179169131031894821449
```

**The takeaway:** the *size* of Pell equation solutions has almost nothing to do with the size of $n$ — it's governed by the **length of the continued-fraction period** of $\sqrt n$, which can spike unpredictably. Chasing the biggest answer means chasing the longest period, not the biggest $n$ — and the only sane way to compare 100,000 such answers is to work in log-space until you know which few actually matter.

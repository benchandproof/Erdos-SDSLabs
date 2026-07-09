# Solution — Problem 2: Equation

> ⚠️ Full spoilers below. Final answer at the bottom.

## Step 1 — Reduce sixth powers to cubes

Substitute $a = x^2$, $b = y^2$ (both positive reals, since $x, y > 0$). Then $x^6 = a^3$, $x^4 = a^2$, $x^2 = a$, and $y^6 = b^3$, so the equation becomes:

$$b^3 = a^3 + 8a^2 - 6a + 8 =: f(a).$$

## Step 2 — Important: this is a curve, not a point

For *every* positive real $a$, $f(a)$ has a unique real cube root, so $b$ is a genuine, continuous function of $a$. **The equation alone does not pin down a single $(x, y)$** — it describes an entire curve of valid solutions. Any claim that "$a$ and $b$ must be integers" would be unjustified; nothing in the problem states that. We have to find the *right* reason to isolate one point.

## Step 3 — Squeeze $f(a)$ between consecutive cubes (true for all real $a > 0$)

Compare $f(a)$ with $(a+1)^3 = a^3 + 3a^2 + 3a + 1$:

$$f(a) - (a+1)^3 = 5a^2 - 9a + 7.$$

Discriminant $= 81 - 140 < 0$, and the leading coefficient is positive, so this is **strictly positive for every real $a$**. Hence $f(a) > (a+1)^3$ always.

Compare $f(a)$ with $(a+3)^3 = a^3 + 9a^2 + 27a + 27$:

$$(a+3)^3 - f(a) = a^2 + 33a + 19,$$

which is clearly positive for $a > 0$. Hence $f(a) < (a+3)^3$ always.

So for **every** point on the curve:

$$(a+1)^3 < f(a) < (a+3)^3 \quad\Longrightarrow\quad a + 1 < b < a + 3.$$

This alone doesn't finish the job — $b$ could be $a + 1.4$, $a + 2.7$, anything in that open interval, for almost every $a$.

## Step 4 — Why the target expression forces us to a single point

We need $3345x + 4321y^2$ to be an **integer**. For a generic $a$, $x = \sqrt{a}$ and $y^2 = f(a)^{1/3}$ are two unrelated irrational numbers — there is no algebraic reason for $3345\sqrt{a} + 4321\, f(a)^{1/3}$ to land exactly on an integer. The only way this sum can be forced to an integer is if **$x$ and $y^2$ are each individually rational** (in fact, since $x = \sqrt a$, exactly if $a$ is a perfect square, and since $y^2 = f(a)^{1/3}$, exactly if $f(a)$ is a perfect cube).

So the real question is: **for which $a$ is $f(a)$ an exact perfect cube?** Check the midpoint of our squeeze, $(a+2)^3$:

$$(a+2)^3 - f(a) = \big(a^3+6a^2+12a+8\big) - \big(a^3+8a^2-6a+8\big) = -2a^2 + 18a = 2a(9-a).$$

This is **exact algebra**, true for all $a$ — no integrality assumed anywhere yet. It's zero only at $a = 0$ or $a = 9$. Since $a = x^2 > 0$, the only candidate is:

$$a = 9.$$

This is not "the integer solution we picked among many" — it is the **unique point on the entire curve where $f(a)$ is exactly a perfect cube**, which is exactly the condition needed for $y^2$ to be rational. Every other point on the curve gives an irrational $y^2$ unrelated to the coefficients $3345$ and $4321$, so it cannot produce an integer.

## Step 5 — Solve at the special point

At $a = 9$:

$$f(9) = 9^3 + 8\cdot 9^2 - 6\cdot 9 + 8 = 729 + 648 - 54 + 8 = 1331 = 11^3.$$

So $b = 11$. Back-substituting:

- $x^2 = a = 9 \Rightarrow x = 3$ (positive root)
- $y^2 = b = 11 \Rightarrow y = \sqrt{11}$ (irrational — consistent with the problem saying "positive **real** numbers," not integers)

## Step 6 — Compute the answer

$$3345x + 4321y^2 = 3345(3) + 4321(11) = 10{,}035 + 47{,}531 = 57{,}566$$

## ✅ Answer

$$\boxed{57{,}566}$$

Well under the $10^7$ bound given in the problem.

**The takeaway:** the squeeze $(a+1)^3 < f(a) < (a+3)^3$ holds everywhere on the curve and narrows the search, but it's not what *proves* uniqueness — it's the exact identity $(a+2)^3 - f(a) = 2a(9-a)$ that does, by showing $a=9$ is the only point where the right-hand side becomes an exact cube. That exactness is what "find *the* integral value" was quietly asking for.

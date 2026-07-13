# Solution — Problem 4: Palindromes

> ⚠️ Full spoilers below. Final answer at the bottom.

## Step 1 — Understand the ask

We need every positive integer $n \le 1{,}000{,}000{,}000$ whose digit-string reads the same forwards and backwards in **three separate bases at once**: base 2 (binary), base 8 (octal), and base 16 (hexadecimal). Then sum all of them.

## Step 2 — Why checking all billion numbers is hopeless

The obvious approach: loop $n$ from $1$ to $10^9$, convert to binary/octal/hex, check if each string is a palindrome. That's a **billion** iterations, each doing three base conversions and three string reversals. Even at a generous few million iterations per second in Python, that's minutes at best — and this is exactly the kind of "small per-step cost, huge iteration count" problem that punishes brute force.

## Step 3 — The key idea: generate palindromes, don't search for them

Instead of testing every number and asking "is this a palindrome?", **build only the palindromes directly** in one base, then just check the other two.

Any palindrome in a given base is completely determined by its *first half* of digits — the second half is forced to be the mirror image. For a $d$-digit palindrome, that means only about $d/2$ digits are actually free to choose. Below $10^9$, hexadecimal numbers have at most 8 digits (since $16^7 < 10^9 < 16^8$), so the free half is at most 4 digits — meaning there are only on the order of $16^4 \approx 65{,}000$ hex palindromes to ever generate, compared to a billion numbers to brute-force check. (Any of the three bases would work equally well here — palindrome counts below a fixed limit are the same order of magnitude, $O(\sqrt{\text{limit}})$, in every base, since roughly half the digits are free either way.)

**Construction:** for each digit-length $d$ from 1 up to the max hex length of $10^9$:
- Take a "half" string of length $\lceil d/2 \rceil$ hex digits, with no leading zero.
- Mirror it onto itself to build the full $d$-digit string (if $d$ is even, mirror the whole half; if $d$ is odd, mirror all but the last digit of the half, so the middle digit isn't duplicated).
- Parse the resulting string back into an integer $n$.

This generates *every* hex palindrome up to $10^9$, and nothing else — a search space of tens of thousands instead of a billion.

## Step 4 — Filter down to the triple-palindromes

For every hex palindrome $n$ generated this way, just check: is `bin(n)` also a palindrome, and is `oct(n)` also a palindrome? If both hold, keep it.

This turns a billion-number brute force into checking maybe 65,000 candidates — each check is cheap (two string reversals) — so the whole search finishes in a fraction of a second.

## Step 5 — Verify the method before trusting it at scale

Before trusting this on the full range, [`solve.py`](solve.py) was cross-checked against a genuine brute-force scan (testing every number directly in all three bases) over a smaller range, $n \le 2{,}000{,}000$. Both methods returned the exact same 14 numbers — confirming the hex-palindrome generation approach misses nothing.

## ✅ Answer

Running the generator up to $10^9$ finds **38** numbers that are simultaneously palindromic in binary, octal, and hex:

```
1, 3, 5, 7, 9, 3951, 4095, 4097, 12291, 20485, 21845, 28679, 30039, 36873,
16187247, 16777215, 16777217, 16781313, 50331651, 50343939, 83886085,
83894277, 83906565, 83914757, 89458005, 89466197, 89478485, 89486677,
117440519, 117448711, 117460999, 117469191, 123012439, 123020631,
123032919, 123041111, 150994953, 151031817
```

$$\boxed{\text{Sum} = 2{,}124{,}805{,}300}$$

**The takeaway:** when a problem's search space is unreasonably huge but its *answer set* has a lot of structure (here: a palindrome is entirely determined by half its digits), don't scan the search space — generate the answer set directly, in whichever base makes that generation cheapest, and only spend real work verifying the survivors.

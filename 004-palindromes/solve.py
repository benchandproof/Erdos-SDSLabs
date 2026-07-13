"""Problem 4 — Palindromes  (erdos.sdslabs.co)

Find the sum of positive integers n <= LIMIT that are palindromes in
binary, octal, AND hexadecimal simultaneously.

Testing all 10^9 numbers one by one (checking 3 bases each) is far too slow
in Python. Instead: generate candidates directly as HEX palindromes (build
the first half of the digit string, mirror it) -- there are only tens of
thousands of those below 10^9, versus a billion numbers to brute force --
then just check each candidate for binary and octal palindrome-ness too.

(0 is excluded: these problems conventionally mean positive integers.)

Run: python solve.py
"""

LIMIT = 1_000_000_000
HEX_DIGITS = "0123456789abcdef"


def is_pal(s: str) -> bool:
    return s == s[::-1]


def _to_hex_str(value: int, length: int) -> str:
    s = ""
    for _ in range(length):
        s = HEX_DIGITS[value % 16] + s
        value //= 16
    return s


def gen_hex_palindromes(limit: int):
    """Yield every positive integer <= limit whose hex representation is a palindrome."""
    max_digits = len(hex(limit)) - 2
    for d in range(1, max_digits + 1):
        half_len = (d + 1) // 2
        start = 1 if half_len == d else 16 ** (half_len - 1)  # no leading zero
        end = 16 ** half_len
        for half_val in range(start, end):
            half_str = _to_hex_str(half_val, half_len)
            full_str = half_str + (half_str[::-1] if d % 2 == 0 else half_str[-2::-1])
            n = int(full_str, 16)
            if n <= limit:
                yield n


def solve():
    hits = []
    for n in gen_hex_palindromes(LIMIT):
        if is_pal(bin(n)[2:]) and is_pal(oct(n)[2:]):
            hits.append(n)
    return sorted(hits)


if __name__ == "__main__":
    hits = solve()
    for n in hits:
        print(f"  {n:>10}  bin={bin(n)[2:]}  oct={oct(n)[2:]}  hex={hex(n)[2:]}")
    print(f"\nCount: {len(hits)}")
    print(f"Sum:   {sum(hits)}")
    assert len(hits) == 38
    assert sum(hits) == 2_124_805_300

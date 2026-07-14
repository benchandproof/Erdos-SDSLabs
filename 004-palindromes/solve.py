import sys
import numpy as np
import math
import random
import sympy
# sys.set_int_max_str_digits(10**9)
# import decimal
# decimal.getcontext().prec = 50


pi = np.pi
t = 10**18
# sys.setrecursionlimit(10**6)
mod = 10**9+7


gcd = lambda a, b: a if b == 0 else gcd(b, a % b)

def power(x, y, mod2):
    temp = 0
    if(y == 0):
        return 1
    temp = power(x, int(y / 2), mod2)%mod2
    if (y % 2 == 0):
        return temp * temp%mod2
    else:
        return x * temp * temp%mod2
  
def modinv(x, mod2):
    return power(x, mod2 - 2)%mod2;
 

def SieveOfEratosthenes(n):
    prime = [True for i in range(n+1)]
    p = 2
    while (p * p <= n):
 
        # If prime[p] is not
        # changed, then it is a prime
        if (prime[p] == True):
 
            # Update all multiples of p
            for i in range(p * p, n+1, p):
                prime[i] = False
        p += 1

    return prime


n = 1_000_000_000

def solve():
    ans = 0

    for j in range(100000):
        i = bin(j)[2:] + bin(j)[2:][::-1]

        x = 0
        for c in range(len(i)):
            x += (i[c] == '1')*(2**(len(i)-c-1))

        if (x<=n) and (oct(x)[2:] == oct(x)[2:][::-1]) and (hex(x)[2:] == hex(x)[2:][::-1]):
            ans += x


        i = bin(j)[2:][:-1] + bin(j)[2:][::-1]

        x = 0
        for c in range(len(i)):
            x += (i[c] == '1')*(2**(len(i)-c-1))

        if (x<=n) and (oct(x)[2:] == oct(x)[2:][::-1]) and (hex(x)[2:] == hex(x)[2:][::-1]):
            ans += x


    print(ans)


for i in range(1):
    solve()
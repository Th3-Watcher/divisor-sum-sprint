import sys
from math import gcd, isqrt
from sys import stdin

def is_prime(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d = n - 1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x == 1 or x == n-1: continue
        for _ in range(r-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def pollard_brent(n):
    if n % 2 == 0: return 2
    if n % 3 == 0: return 3
    while True:
        y = 1; c = 2; m = 128
        g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y*y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r-k)):
                    y = (y*y + c) % n
                    q = q * abs(x-y) % n
                g = gcd(q, n)
                k += m
            r *= 2
        if g == n:
            g = 1; y = ys
            while g == 1:
                y = (y*y + c) % n
                g = gcd(abs(x-y), n)
        if g != n: return g
        c += 1

def factor(n):
    if n == 1: return {}
    if is_prime(n): return {n: 1}
    d = pollard_brent(n)
    f1 = factor(d); f2 = factor(n//d)
    for p,e in f2.items(): f1[p] = f1.get(p,0)+e
    return f1

def sigma(n):
    if n == 1: return 1
    total = 1
    for p, e in factor(n).items():
        total *= (pow(p, e+1) - 1) // (p - 1)
    return total

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    out = []
    for i in range(1, n+1):
        out.append(str(sigma(int(data[i]))))
    sys.stdout.write('\n'.join(out) + '\n')

main()

import sys
from math import gcd, isqrt

def solve():
    x = int(sys.stdin.read().strip())
    best_a, best_b = 1, x
    for d in range(1, isqrt(x) + 1):
        if x % d == 0:
            other = x // d
            if gcd(d, other) == 1:
                best_a, best_b = d, other
    print(f"{best_a} {best_b}")

if __name__ == '__main__':
    solve()

import sys
from math import isqrt

def solve():
    s1, s2, s3 = map(int, sys.stdin.read().split())
    a = isqrt(s1 * s2 // s3)
    b = isqrt(s1 * s3 // s2)
    c = isqrt(s2 * s3 // s1)
    print(4 * (a + b + c))

if __name__ == '__main__':
    solve()

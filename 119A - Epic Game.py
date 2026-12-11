import sys
from math import gcd

def solve():
    a, b, n = map(int, sys.stdin.read().split())
    turn = 0
    while n > 0:
        take = gcd(a if turn == 0 else b, n)
        if n < take:
            break
        n -= take
        turn ^= 1
    print(1 if turn == 0 else 0)

if __name__ == '__main__':
    solve()

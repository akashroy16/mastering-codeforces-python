import sys
from math import gcd

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        a = int(data[idx])
        b = int(data[idx + 1])
        idx += 2
        if b % a == 0:
            out.append(str(b * (b // a)))
        else:
            out.append(str(a * b // gcd(a, b)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

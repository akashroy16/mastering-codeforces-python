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
        n = int(data[idx])
        idx += 1
        a = [int(x) for x in data[idx : idx + n]]
        idx += n
        g = 0
        for i in range(n // 2):
            g = gcd(g, abs(a[i] - a[n - 1 - i]))
        out.append(str(g))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

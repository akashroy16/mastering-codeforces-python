import sys
from math import isqrt

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    out = []
    for i in range(1, t + 1):
        s = int(data[i])
        r = isqrt(s)
        out.append(str(r if r * r == s else r + 1))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

import sys
from math import isqrt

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
        s = data[idx + 1]
        idx += 2
        r = isqrt(n)
        if r * r != n:
            out.append("No")
            continue
        ok = True
        for i in range(r):
            for j in range(r):
                expected = '1' if (i == 0 or i == r - 1 or j == 0 or j == r - 1) else '0'
                if s[i * r + j] != expected:
                    ok = False
                    break
            if not ok:
                break
        out.append("Yes" if ok else "No")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

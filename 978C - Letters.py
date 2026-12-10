import sys
from bisect import bisect_left

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    m = int(data[1])
    pref = [0] * n
    curr = 0
    for i in range(n):
        curr += int(data[2 + i])
        pref[i] = curr
    idx = 2 + n
    out = []
    for _ in range(m):
        b = int(data[idx])
        idx += 1
        d = bisect_left(pref, b)
        prev = pref[d - 1] if d > 0 else 0
        out.append(f"{d + 1} {b - prev}")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

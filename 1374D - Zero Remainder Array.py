import sys
from collections import Counter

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
        k = int(data[idx + 1])
        idx += 2
        rems = []
        for _ in range(n):
            v = int(data[idx])
            idx += 1
            r = (k - v % k) % k
            if r > 0:
                rems.append(r)
        if not rems:
            out.append("0")
            continue
        cnt = Counter(rems)
        ans = 0
        for r, c in cnt.items():
            cand = (c - 1) * k + r + 1
            if cand > ans:
                ans = cand
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

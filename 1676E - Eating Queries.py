import sys
from bisect import bisect_left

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
        q = int(data[idx + 1])
        idx += 2
        a = sorted((int(x) for x in data[idx : idx + n]), reverse=True)
        idx += n
        pref = [0] * n
        curr = 0
        for i in range(n):
            curr += a[i]
            pref[i] = curr
        for _ in range(q):
            x = int(data[idx])
            idx += 1
            pos = bisect_left(pref, x)
            if pos == n:
                out.append("-1")
            else:
                out.append(str(pos + 1))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

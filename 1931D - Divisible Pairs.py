import sys
from collections import defaultdict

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
        x = int(data[idx + 1])
        y = int(data[idx + 2])
        idx += 3
        a = [int(v) for v in data[idx : idx + n]]
        idx += n
        counts = defaultdict(int)
        ans = 0
        for v in a:
            rx = v % x
            ry = v % y
            ans += counts[((x - rx) % x, ry)]
            counts[(rx, ry)] += 1
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

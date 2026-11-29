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
        idx += 1
        a = [int(x) for x in data[idx : idx + n]]
        idx += n
        counts = Counter(a)
        keys = sorted(counts.keys())
        ans = 0
        prev_k = -2
        prev_c = 0
        for k in keys:
            c = counts[k]
            if k == prev_k + 1:
                if c > prev_c:
                    ans += c - prev_c
            else:
                ans += c
            prev_k = k
            prev_c = c
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

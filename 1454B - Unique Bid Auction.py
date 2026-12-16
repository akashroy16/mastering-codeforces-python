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
        cnt = Counter(a)
        best_val = 10**18
        best_idx = -1
        for i, val in enumerate(a):
            if cnt[val] == 1 and val < best_val:
                best_val = val
                best_idx = i + 1
        out.append(str(best_idx))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

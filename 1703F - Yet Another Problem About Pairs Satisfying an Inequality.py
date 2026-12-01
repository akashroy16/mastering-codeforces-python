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
        idx += 1
        good_indices = []
        ans = 0
        for i in range(1, n + 1):
            v = int(data[idx])
            idx += 1
            if v < i:
                ans += bisect_left(good_indices, v)
                good_indices.append(i)
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

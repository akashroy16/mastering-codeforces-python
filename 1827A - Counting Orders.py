import sys
from bisect import bisect_right

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    MOD = 10**9 + 7
    for _ in range(t):
        n = int(data[idx])
        idx += 1
        a = sorted(int(x) for x in data[idx : idx + n])
        idx += n
        b = sorted((int(x) for x in data[idx : idx + n]), reverse=True)
        idx += n
        ans = 1
        for i, val in enumerate(b):
            cnt = n - bisect_right(a, val)
            ways = cnt - i
            if ways <= 0:
                ans = 0
                break
            ans = (ans * ways) % MOD
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

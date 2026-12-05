import sys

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
        s = [0] + [int(x) for x in data[idx : idx + n]]
        idx += n
        dp = [1] * (n + 1)
        for i in range(1, n + 1):
            for j in range(2 * i, n + 1, i):
                if s[j] > s[i] and dp[i] + 1 > dp[j]:
                    dp[j] = dp[i] + 1
        out.append(str(max(dp[1:])))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

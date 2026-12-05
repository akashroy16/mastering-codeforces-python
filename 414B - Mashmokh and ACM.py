import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    k = int(data[1])
    MOD = 10**9 + 7
    dp = [1] * (n + 1)
    dp[0] = 0
    for _ in range(k - 1):
        ndp = [0] * (n + 1)
        for i in range(1, n + 1):
            val = dp[i]
            if val:
                for j in range(i, n + 1, i):
                    ndp[j] = (ndp[j] + val) % MOD
        dp = ndp
    print(sum(dp[1:]) % MOD)

if __name__ == '__main__':
    solve()

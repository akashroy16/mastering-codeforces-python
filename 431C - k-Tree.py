import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    k = int(data[1])
    d = int(data[2])
    MOD = 10**9 + 7
    dp0 = [0] * (n + 1)
    dp1 = [0] * (n + 1)
    dp0[0] = 1
    for i in range(1, n + 1):
        for w in range(1, min(k, i) + 1):
            if w < d:
                dp0[i] = (dp0[i] + dp0[i - w]) % MOD
                dp1[i] = (dp1[i] + dp1[i - w]) % MOD
            else:
                dp1[i] = (dp1[i] + dp0[i - w] + dp1[i - w]) % MOD
    print(dp1[n])

if __name__ == '__main__':
    solve()

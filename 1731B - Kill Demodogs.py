import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    MOD = 10**9 + 7
    inv6 = pow(6, MOD - 2, MOD)
    t = int(data[0])
    out = []
    for i in range(1, t + 1):
        n = int(data[i]) % MOD
        s = n * (n + 1) % MOD * (4 * n - 1) % MOD * inv6 % MOD
        out.append(str(s * 2022 % MOD))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

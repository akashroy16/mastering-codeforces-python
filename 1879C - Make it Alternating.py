import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    MOD = 998244353
    MAX = 200005
    fact = [1] * MAX
    for i in range(1, MAX):
        fact[i] = fact[i - 1] * i % MOD
    t = int(data[0])
    out = []
    for i in range(1, t + 1):
        s = data[i]
        runs = []
        cnt = 1
        for j in range(1, len(s)):
            if s[j] == s[j - 1]:
                cnt += 1
            else:
                runs.append(cnt)
                cnt = 1
        runs.append(cnt)
        ops = len(s) - len(runs)
        ways = 1
        for r in runs:
            ways = ways * r % MOD
        ways = ways * fact[ops] % MOD
        out.append(f"{ops} {ways}")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

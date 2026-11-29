import sys
from math import gcd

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
        evens = [x for x in a if x % 2 == 0]
        odds = [x for x in a if x % 2 == 1]
        b = evens + odds
        ans = 0
        for i in range(n):
            for j in range(i + 1, n):
                if gcd(b[i], 2 * b[j]) > 1:
                    ans += 1
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

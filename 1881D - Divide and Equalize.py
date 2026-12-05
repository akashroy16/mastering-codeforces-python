import sys
from collections import defaultdict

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
        factors = defaultdict(int)
        for x in a:
            d = 2
            while d * d <= x:
                while x % d == 0:
                    factors[d] += 1
                    x //= d
                d += 1
            if x > 1:
                factors[x] += 1
        ok = all(c % n == 0 for c in factors.values())
        out.append("YES" if ok else "NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

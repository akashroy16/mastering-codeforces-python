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
        w = [int(x) for x in data[idx : idx + n]]
        idx += n
        cnt = Counter(w)
        best = 0
        for s in range(2, 2 * n + 1):
            teams = 0
            for x, c in cnt.items():
                y = s - x
                if y < x:
                    continue
                if y == x:
                    teams += c // 2
                elif y in cnt:
                    teams += min(c, cnt[y])
            if teams > best:
                best = teams
        out.append(str(best))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

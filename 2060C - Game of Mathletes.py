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
        k = int(data[idx + 1])
        idx += 2
        cnt = Counter(int(x) for x in data[idx : idx + n])
        idx += n
        score = 0
        for x in list(cnt.keys()):
            y = k - x
            if x == y:
                score += cnt[x] // 2
            elif x < y and y in cnt:
                score += min(cnt[x], cnt[y])
        out.append(str(score))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

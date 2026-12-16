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
        a = int(data[idx])
        b = int(data[idx + 1])
        k = int(data[idx + 2])
        idx += 3
        boys = data[idx : idx + k]
        idx += k
        girls = data[idx : idx + k]
        idx += k
        cb = Counter(boys)
        cg = Counter(girls)
        ans = 0
        for i in range(k):
            ans += k - cb[boys[i]] - cg[girls[i]] + 1
        out.append(str(ans // 2))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

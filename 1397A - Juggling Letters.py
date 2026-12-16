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
        strs = data[idx + 1 : idx + 1 + n]
        idx += 1 + n
        cnt = Counter("".join(strs))
        if all(v % n == 0 for v in cnt.values()):
            out.append("YES")
        else:
            out.append("NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

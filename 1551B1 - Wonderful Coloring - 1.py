import sys
from collections import Counter

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    out = []
    for i in range(1, t + 1):
        cnt = Counter(data[i])
        k = sum(min(2, c) for c in cnt.values())
        out.append(str(k // 2))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

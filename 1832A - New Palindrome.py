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
        s = data[i]
        half = s[: len(s) // 2]
        out.append("YES" if len(set(half)) > 1 else "NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        s = data[idx + 1]
        idx += 2
        counts = Counter(s)
        solved = 0
        for ch, cnt in counts.items():
            req = ord(ch) - ord('A') + 1
            if cnt >= req:
                solved += 1
        out.append(str(solved))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

import sys
from collections import Counter

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    k = int(data[0])
    s = data[1]
    cnt = Counter(s)
    part = []
    for ch, c in cnt.items():
        if c % k != 0:
            print("-1")
            return
        part.append(ch * (c // k))
    print("".join(part) * k)

if __name__ == '__main__':
    solve()

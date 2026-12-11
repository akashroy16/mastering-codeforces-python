import sys
from collections import Counter

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    a = data[1 : 1 + n]
    print(max(Counter(a).values()))

if __name__ == '__main__':
    solve()

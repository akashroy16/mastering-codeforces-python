import sys
from collections import Counter

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    times = [(data[1 + 2 * i], data[2 + 2 * i]) for i in range(n)]
    print(max(Counter(times).values()))

if __name__ == '__main__':
    solve()

import sys
from collections import deque

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    s = data[1]
    dq = deque()
    for i in range(n):
        if (n - i) % 2 == 1:
            dq.append(s[i])
        else:
            dq.appendleft(s[i])
    print("".join(dq))

if __name__ == '__main__':
    solve()

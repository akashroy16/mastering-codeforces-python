import sys

def solve():
    s = sys.stdin.readline().strip()
    steps = 0
    while len(s) > 1:
        s = str(sum(int(c) for c in s))
        steps += 1
    print(steps)

if __name__ == '__main__':
    solve()

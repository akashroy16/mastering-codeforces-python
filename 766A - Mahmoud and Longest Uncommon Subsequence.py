import sys

def solve():
    a = sys.stdin.readline().strip()
    b = sys.stdin.readline().strip()
    if a == b:
        print(-1)
    else:
        print(max(len(a), len(b)))

if __name__ == '__main__':
    solve()

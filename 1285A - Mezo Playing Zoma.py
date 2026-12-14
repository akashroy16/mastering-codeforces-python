import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    print(int(data[0]) + 1)

if __name__ == '__main__':
    solve()

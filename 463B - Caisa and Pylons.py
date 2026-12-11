import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    h = [int(x) for x in data[1 : 1 + n]]
    print(max(h))

if __name__ == '__main__':
    solve()

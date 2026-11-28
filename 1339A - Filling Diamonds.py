import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    print("\n".join(data[1 : t + 1]))

if __name__ == '__main__':
    solve()

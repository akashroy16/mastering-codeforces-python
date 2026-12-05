import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    d1, d2, d3 = map(int, data[:3])
    print(min(d1 + d2 + d3, 2 * (d1 + d2), 2 * (d1 + d3), 2 * (d2 + d3)))

if __name__ == '__main__':
    solve()

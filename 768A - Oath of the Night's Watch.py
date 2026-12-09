import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    a = [int(x) for x in data[1 : n + 1]]
    mn = min(a)
    mx = max(a)
    print(sum(1 for x in a if mn < x < mx))

if __name__ == '__main__':
    solve()

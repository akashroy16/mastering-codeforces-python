import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    a = sorted(int(x) for x in data[1 : 1 + n])
    ans = sum(a[i + 1] - a[i] for i in range(0, n, 2))
    print(ans)

if __name__ == '__main__':
    solve()

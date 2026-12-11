import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    a = sorted(int(x) for x in data[1 : 1 + n])
    l = 0
    best = 0
    for r in range(n):
        while a[r] - a[l] > 5:
            l += 1
        if r - l + 1 > best:
            best = r - l + 1
    print(best)

if __name__ == '__main__':
    solve()

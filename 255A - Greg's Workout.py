import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    a = [int(x) for x in data[1 : n + 1]]
    totals = [0, 0, 0]
    for i, x in enumerate(a):
        totals[i % 3] += x
    names = ["chest", "biceps", "back"]
    best = max(range(3), key=lambda i: totals[i])
    print(names[best])

if __name__ == '__main__':
    solve()

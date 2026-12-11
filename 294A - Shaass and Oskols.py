import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    birds = [int(x) for x in data[1 : 1 + n]]
    m = int(data[1 + n])
    idx = 2 + n
    for _ in range(m):
        x = int(data[idx]) - 1
        y = int(data[idx + 1])
        idx += 2
        left = y - 1
        right = birds[x] - y
        if x > 0:
            birds[x - 1] += left
        if x + 1 < n:
            birds[x + 1] += right
        birds[x] = 0
    print("\n".join(map(str, birds)))

if __name__ == '__main__':
    solve()

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        n = int(data[idx])
        grid = data[idx + 1 : idx + 1 + n]
        idx += 1 + n
        ops = 0
        for r in range((n + 1) // 2):
            for c in range(n // 2):
                v1 = int(grid[r][c])
                v2 = int(grid[c][n - 1 - r])
                v3 = int(grid[n - 1 - r][n - 1 - c])
                v4 = int(grid[n - 1 - c][r])
                s = v1 + v2 + v3 + v4
                ops += min(s, 4 - s)
        out.append(str(ops))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

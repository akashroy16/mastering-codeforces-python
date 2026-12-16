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
        m = int(data[idx + 1])
        grid = data[idx + 2 : idx + 2 + n]
        idx += 2 + n
        ans = 0
        for r in range(n - 1):
            if grid[r][m - 1] != 'D':
                ans += 1
        for c in range(m - 1):
            if grid[n - 1][c] != 'R':
                ans += 1
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

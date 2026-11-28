import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    m = int(data[1])
    grid = data[2 : 2 + n]
    out = []
    for r in range(n):
        row = []
        for c in range(m):
            if grid[r][c] == '-':
                row.append('-')
            else:
                row.append('B' if (r + c) % 2 == 0 else 'W')
        out.append("".join(row))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

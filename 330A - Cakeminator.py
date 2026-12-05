import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    r = int(data[0])
    c = int(data[1])
    grid = data[2 : 2 + r]
    bad_rows = sum(1 for row in grid if 'S' in row)
    bad_cols = sum(1 for j in range(c) if any(grid[i][j] == 'S' for i in range(r)))
    print(r * c - bad_rows * bad_cols)

if __name__ == '__main__':
    solve()

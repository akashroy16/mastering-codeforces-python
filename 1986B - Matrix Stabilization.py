import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    for _ in range(t):
        n = int(data[idx])
        m = int(data[idx + 1])
        idx += 2
        g = [[int(data[idx + r * m + c]) for c in range(m)] for r in range(n)]
        idx += n * m
        for r in range(n):
            for c in range(m):
                mx_nb = 0
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < m and g[nr][nc] > mx_nb:
                        mx_nb = g[nr][nc]
                if g[r][c] > mx_nb:
                    g[r][c] = mx_nb
        for r in range(n):
            out.append(" ".join(map(str, g[r])))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

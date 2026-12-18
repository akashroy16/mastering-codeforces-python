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
        idx += 2
        g = [[int(data[idx + r * m + c]) for c in range(m)] for r in range(n)]
        idx += n * m
        d1 = {}
        d2 = {}
        for r in range(n):
            for c in range(m):
                k1 = r - c
                k2 = r + c
                d1[k1] = d1.get(k1, 0) + g[r][c]
                d2[k2] = d2.get(k2, 0) + g[r][c]
        best = 0
        for r in range(n):
            for c in range(m):
                val = d1[r - c] + d2[r + c] - g[r][c]
                if val > best:
                    best = val
        out.append(str(best))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

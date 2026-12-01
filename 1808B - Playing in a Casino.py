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
        cols = [[] for _ in range(m)]
        for _ in range(n):
            for j in range(m):
                cols[j].append(int(data[idx + j]))
            idx += m
        ans = 0
        for j in range(m):
            cols[j].sort()
            for i in range(n):
                ans += cols[j][i] * (2 * i - n + 1)
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

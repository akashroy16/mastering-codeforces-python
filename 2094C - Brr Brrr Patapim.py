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
        idx += 1
        p = [0] * (2 * n + 1)
        used = set()
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                val = int(data[idx])
                idx += 1
                p[i + j] = val
                used.add(val)
        for v in range(1, 2 * n + 1):
            if v not in used:
                p[1] = v
                break
        out.append(" ".join(map(str, p[1:])))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

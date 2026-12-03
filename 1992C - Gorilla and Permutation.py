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
        k = int(data[idx + 2])
        idx += 3
        res = list(range(n, m, -1)) + list(range(1, m + 1))
        out.append(" ".join(map(str, res)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

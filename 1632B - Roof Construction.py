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
        k = 1
        while (k << 1) < n:
            k <<= 1
        res = list(range(k - 1, -1, -1)) + list(range(k, n))
        out.append(" ".join(map(str, res)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

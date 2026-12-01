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
        k = int(data[idx + 1])
        idx += 2
        res = list(range(1, k + 1)) + list(range(n, k, -1))
        out.append(" ".join(map(str, res)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        res = [str(2 * i + 1) for i in range(n)]
        out.append(" ".join(res))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        n, a, b, c, d = map(int, data[idx : idx + 5])
        idx += 5
        lo = n * (a - b)
        hi = n * (a + b)
        if hi < c - d or lo > c + d:
            out.append("No")
        else:
            out.append("Yes")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        r = int(data[idx])
        b = int(data[idx + 1])
        d = int(data[idx + 2])
        idx += 3
        if r > b:
            r, b = b, r
        if b <= r * (d + 1):
            out.append("YES")
        else:
            out.append("NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        a = [int(x) for x in data[idx : idx + n]]
        idx += n
        b = [int(x) for x in data[idx : idx + n]]
        idx += n
        mx1 = 0
        mx2 = 0
        for i in range(n):
            u, v = (a[i], b[i]) if a[i] < b[i] else (b[i], a[i])
            if u > mx1:
                mx1 = u
            if v > mx2:
                mx2 = v
        out.append(str(mx1 * mx2))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

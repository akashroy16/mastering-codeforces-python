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
        c = [a[i] - b[i] for i in range(n)]
        mx = max(c)
        res = [str(i + 1) for i in range(n) if c[i] == mx]
        out.append(str(len(res)))
        out.append(" ".join(res))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    out = []
    for i in range(1, t + 1):
        n = int(data[i])
        res = []
        l = 1
        r = 3 * n
        for _ in range(n):
            res.append(str(l))
            res.append(str(r - 1))
            res.append(str(r))
            l += 1
            r -= 2
        out.append(" ".join(res))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

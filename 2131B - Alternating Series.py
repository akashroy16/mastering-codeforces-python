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
        for j in range(n):
            if j % 2 == 0:
                res.append("-1")
            elif j == n - 1:
                res.append("2")
            else:
                res.append("3")
        out.append(" ".join(res))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

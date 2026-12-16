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
        out.append("2")
        if n == 2:
            out.append("1 2")
            continue
        out.append(f"{n - 2} {n}")
        cur = n - 1
        for x in range(n - 3, 0, -1):
            out.append(f"{x} {cur}")
            cur = (cur + x + 1) // 2
    print("\n".join(out))

if __name__ == '__main__':
    solve()

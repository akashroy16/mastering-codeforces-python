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
        if n % 2 == 1:
            out.append("NO")
        else:
            out.append("YES")
            parts = ["AA" if j % 2 == 0 else "BB" for j in range(n // 2)]
            out.append("".join(parts))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

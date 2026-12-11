import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    seen = set()
    out = []
    for i in range(1, 1 + n):
        name = data[i]
        if name in seen:
            out.append("YES")
        else:
            out.append("NO")
            seen.add(name)
    print("\n".join(out))

if __name__ == '__main__':
    solve()

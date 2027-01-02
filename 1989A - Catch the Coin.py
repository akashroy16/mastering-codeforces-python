import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    idx = 1
    out = []
    for _ in range(n):
        y = int(data[idx + 1])
        idx += 2
        out.append("YES" if y >= -1 else "NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

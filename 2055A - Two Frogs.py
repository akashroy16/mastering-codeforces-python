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
        a = int(data[idx + 1])
        b = int(data[idx + 2])
        idx += 3
        out.append("YES" if abs(a - b) % 2 == 0 else "NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

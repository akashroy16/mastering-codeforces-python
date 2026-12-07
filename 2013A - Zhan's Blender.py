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
        x = int(data[idx + 1])
        y = int(data[idx + 2])
        idx += 3
        rate = min(x, y)
        out.append(str((n + rate - 1) // rate))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        m = int(data[idx + 1])
        l = int(data[idx + 2])
        r = int(data[idx + 3])
        idx += 4
        left = min(-l, m)
        right = m - left
        out.append(f"{-left} {right}")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        x = int(data[idx])
        y = int(data[idx + 1])
        k = int(data[idx + 2])
        idx += 3
        mx = (x + k - 1) // k
        my = (y + k - 1) // k
        if mx > my:
            out.append(str(2 * mx - 1))
        else:
            out.append(str(2 * my))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

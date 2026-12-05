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
        xa, ya = int(data[idx]), int(data[idx + 1])
        xb, yb = int(data[idx + 2]), int(data[idx + 3])
        xf, yf = int(data[idx + 4]), int(data[idx + 5])
        idx += 6
        dist = abs(xa - xb) + abs(ya - yb)
        if (xa == xb == xf and min(ya, yb) < yf < max(ya, yb)) or (
            ya == yb == yf and min(xa, xb) < xf < max(xa, xb)
        ):
            dist += 2
        out.append(str(dist))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

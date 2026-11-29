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
        w = int(data[idx])
        h = int(data[idx + 1])
        idx += 2
        ans = 0
        for side in range(4):
            k = int(data[idx])
            pts = [int(x) for x in data[idx + 1 : idx + 1 + k]]
            idx += 1 + k
            span = pts[-1] - pts[0]
            height = h if side < 2 else w
            if span * height > ans:
                ans = span * height
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

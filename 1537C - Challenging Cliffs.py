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
        idx += 1
        h = sorted(int(x) for x in data[idx : idx + n])
        idx += n
        if n == 2:
            out.append(f"{h[0]} {h[1]}")
            continue
        best_i = 0
        best_diff = h[1] - h[0]
        for i in range(1, n - 1):
            if h[i + 1] - h[i] < best_diff:
                best_diff = h[i + 1] - h[i]
                best_i = i
        res = h[best_i + 1 :] + h[: best_i + 1]
        out.append(" ".join(map(str, res)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        f = int(data[idx + 1])
        a = int(data[idx + 2])
        b = int(data[idx + 3])
        idx += 4
        m = [int(x) for x in data[idx : idx + n]]
        idx += n
        prev = 0
        for x in m:
            cost = min((x - prev) * a, b)
            f -= cost
            prev = x
        out.append("YES" if f > 0 else "NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        x = int(data[idx + 2])
        y = int(data[idx + 3])
        rows = data[idx + 4 : idx + 4 + n]
        idx += 4 + n
        cost2 = min(2 * x, y)
        cost = 0
        for r in rows:
            c = 0
            for ch in r:
                if ch == '.':
                    c += 1
                else:
                    cost += (c // 2) * cost2 + (c % 2) * x
                    c = 0
            cost += (c // 2) * cost2 + (c % 2) * x
        out.append(str(cost))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

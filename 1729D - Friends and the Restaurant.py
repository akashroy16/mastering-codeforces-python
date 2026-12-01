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
        x = [int(v) for v in data[idx : idx + n]]
        idx += n
        y = [int(v) for v in data[idx : idx + n]]
        idx += n
        diff = sorted(y[i] - x[i] for i in range(n))
        l, r = 0, n - 1
        days = 0
        while l < r:
            if diff[l] + diff[r] >= 0:
                days += 1
                l += 1
                r -= 1
            else:
                l += 1
        out.append(str(days))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        h = int(data[idx + 1])
        idx += 2
        a = [int(x) for x in data[idx : idx + n]]
        idx += n
        lo, hi = 1, h
        ans = h
        while lo <= hi:
            mid = (lo + hi) // 2
            dmg = mid
            for i in range(n - 1):
                dmg += min(mid, a[i + 1] - a[i])
            if dmg >= h:
                ans = mid
                hi = mid - 1
            else:
                lo = mid + 1
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

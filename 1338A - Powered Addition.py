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
        a = [int(x) for x in data[idx : idx + n]]
        idx += n
        mx = a[0]
        max_diff = 0
        for x in a[1:]:
            if x < mx:
                if mx - x > max_diff:
                    max_diff = mx - x
            else:
                mx = x
        ans = 0
        while (1 << ans) - 1 < max_diff:
            ans += 1
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

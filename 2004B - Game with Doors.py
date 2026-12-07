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
        l, r = int(data[idx]), int(data[idx + 1])
        L, R = int(data[idx + 2]), int(data[idx + 3])
        idx += 4
        lo = max(l, L)
        hi = min(r, R)
        if lo > hi:
            out.append("1")
        else:
            ans = hi - lo
            if min(l, L) < lo:
                ans += 1
            if max(r, R) > hi:
                ans += 1
            out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

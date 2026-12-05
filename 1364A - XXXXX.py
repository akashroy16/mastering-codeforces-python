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
        x = int(data[idx + 1])
        idx += 2
        a = [int(v) for v in data[idx : idx + n]]
        idx += n
        if sum(a) % x != 0:
            out.append(str(n))
            continue
        l = 0
        while l < n and a[l] % x == 0:
            l += 1
        r = n - 1
        while r >= 0 and a[r] % x == 0:
            r -= 1
        if l == n:
            out.append("-1")
        else:
            out.append(str(max(n - l - 1, r)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

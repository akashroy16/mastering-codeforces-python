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
        a = data[idx : idx + n]
        idx += n
        l = 0
        while l < n and a[l] == a[0]:
            l += 1
        r = 0
        while r < n and a[n - 1 - r] == a[-1]:
            r += 1
        if a[0] == a[-1]:
            out.append(str(max(0, n - l - r)))
        else:
            out.append(str(n - max(l, r)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

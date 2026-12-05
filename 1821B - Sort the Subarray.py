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
        b = [int(x) for x in data[idx : idx + n]]
        idx += n
        l = 0
        while l < n and a[l] == b[l]:
            l += 1
        r = n - 1
        while r >= 0 and a[r] == b[r]:
            r -= 1
        while l > 0 and b[l - 1] <= b[l]:
            l -= 1
        while r + 1 < n and b[r + 1] >= b[r]:
            r += 1
        out.append(f"{l + 1} {r + 1}")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

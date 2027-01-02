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
        s = data[idx + n]
        idx += n + 1
        pref = [0] * (n + 1)
        for i in range(n):
            pref[i + 1] = pref[i] + a[i]
        l, r = 0, n - 1
        ans = 0
        while l < r:
            while l < r and s[l] != 'L':
                l += 1
            while l < r and s[r] != 'R':
                r -= 1
            if l < r:
                ans += pref[r + 1] - pref[l]
                l += 1
                r -= 1
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        q = int(data[idx + 1])
        idx += 2
        a = [int(x) for x in data[idx : idx + n]]
        idx += n
        b = [int(x) for x in data[idx : idx + n]]
        idx += n
        suf = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suf[i] = max(a[i], b[i], suf[i + 1])
        pref = [0] * (n + 1)
        for i in range(n):
            pref[i + 1] = pref[i] + suf[i]
        res = []
        for _ in range(q):
            l = int(data[idx])
            r = int(data[idx + 1])
            idx += 2
            res.append(str(pref[r] - pref[l - 1]))
        out.append(" ".join(res))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

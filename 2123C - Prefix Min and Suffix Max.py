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
        pref_min = [0] * n
        pref_min[0] = a[0]
        for i in range(1, n):
            pref_min[i] = min(pref_min[i - 1], a[i])
        suff_max = [0] * n
        suff_max[-1] = a[-1]
        for i in range(n - 2, -1, -1):
            suff_max[i] = max(suff_max[i + 1], a[i])
        res = ['1' if a[i] == pref_min[i] or a[i] == suff_max[i] else '0' for i in range(n)]
        out.append("".join(res))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

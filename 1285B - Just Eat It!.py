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
        ok = True
        pref = 0
        for i in range(n - 1):
            pref += a[i]
            if pref <= 0:
                ok = False
                break
        suff = 0
        for i in range(n - 1, 0, -1):
            suff += a[i]
            if suff <= 0:
                ok = False
                break
        out.append("YES" if ok else "NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

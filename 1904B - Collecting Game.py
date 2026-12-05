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
        a = [(int(data[idx + i]), i) for i in range(n)]
        idx += n
        a.sort()
        pref = [0] * n
        pref[0] = a[0][0]
        for i in range(1, n):
            pref[i] = pref[i - 1] + a[i][0]
        reach = [0] * n
        reach[n - 1] = n - 1
        for i in range(n - 2, -1, -1):
            if pref[i] >= a[i + 1][0]:
                reach[i] = reach[i + 1]
            else:
                reach[i] = i
        ans = [0] * n
        for i in range(n):
            ans[a[i][1]] = reach[i]
        out.append(" ".join(map(str, ans)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

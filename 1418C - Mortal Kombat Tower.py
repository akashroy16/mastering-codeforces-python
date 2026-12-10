import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    inf = 10**9
    for _ in range(t):
        n = int(data[idx])
        idx += 1
        a = [int(x) for x in data[idx : idx + n]]
        idx += n
        dp_f = [inf] * (n + 1)
        dp_m = [inf] * (n + 1)
        dp_f[0] = 0
        for i in range(n):
            if dp_f[i] < inf:
                c1 = dp_f[i] + a[i]
                if c1 < dp_m[i + 1]:
                    dp_m[i + 1] = c1
                if i + 2 <= n:
                    c2 = dp_f[i] + a[i] + a[i + 1]
                    if c2 < dp_m[i + 2]:
                        dp_m[i + 2] = c2
            if dp_m[i] < inf:
                if dp_m[i] < dp_f[i + 1]:
                    dp_f[i + 1] = dp_m[i]
                if i + 2 <= n and dp_m[i] < dp_f[i + 2]:
                    dp_f[i + 2] = dp_m[i]
        out.append(str(min(dp_f[n], dp_m[n])))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

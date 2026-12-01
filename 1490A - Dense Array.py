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
        ans = 0
        for i in range(n - 1):
            mn = min(a[i], a[i + 1])
            mx = max(a[i], a[i + 1])
            while mn * 2 < mx:
                mn *= 2
                ans += 1
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

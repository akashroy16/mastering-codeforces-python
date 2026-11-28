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
        k = int(data[idx + 1])
        idx += 2
        a = [int(x) for x in data[idx : idx + n * k]]
        idx += n * k
        step = n - (n + 1) // 2 + 1
        ans = 0
        pos = n * k - step
        for _ in range(k):
            ans += a[pos]
            pos -= step
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

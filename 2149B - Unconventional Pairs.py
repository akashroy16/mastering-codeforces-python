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
        a = sorted(int(x) for x in data[idx : idx + n])
        idx += n
        ans = 0
        for i in range(0, n, 2):
            if a[i + 1] - a[i] > ans:
                ans = a[i + 1] - a[i]
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

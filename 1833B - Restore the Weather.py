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
        a = [(int(data[idx + i]), i) for i in range(n)]
        idx += n
        b = sorted(int(x) for x in data[idx : idx + n])
        idx += n
        a.sort()
        ans = [0] * n
        for i in range(n):
            ans[a[i][1]] = b[i]
        out.append(" ".join(map(str, ans)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

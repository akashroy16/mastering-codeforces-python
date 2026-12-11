import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    k = int(data[1])
    idx = 2
    ans = -10**18
    for _ in range(n):
        f = int(data[idx])
        t = int(data[idx + 1])
        idx += 2
        joy = f if t <= k else f - (t - k)
        if joy > ans:
            ans = joy
    print(ans)

if __name__ == '__main__':
    solve()

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    qs = [int(data[i]) for i in range(1, t + 1)]
    mx = max(qs)
    ans = [0] * (mx + 1)
    s_dig = [0] * (mx + 1)
    for i in range(1, mx + 1):
        s_dig[i] = s_dig[i // 10] + (i % 10)
        ans[i] = ans[i - 1] + s_dig[i]
    print("\n".join(str(ans[q]) for q in qs))

if __name__ == '__main__':
    solve()

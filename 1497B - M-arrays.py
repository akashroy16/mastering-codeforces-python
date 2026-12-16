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
        m = int(data[idx + 1])
        idx += 2
        cnt = [0] * m
        for _ in range(n):
            cnt[int(data[idx]) % m] += 1
            idx += 1
        ans = 1 if cnt[0] > 0 else 0
        for r in range(1, (m + 1) // 2):
            c1 = cnt[r]
            c2 = cnt[m - r]
            if c1 == 0 and c2 == 0:
                continue
            if abs(c1 - c2) <= 1:
                ans += 1
            else:
                ans += abs(c1 - c2)
        if m % 2 == 0 and cnt[m // 2] > 0:
            ans += 1
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        ans = 10**18
        for _ in range(n):
            d = int(data[idx])
            s = int(data[idx + 1])
            idx += 2
            limit = d + (s - 1) // 2
            if limit < ans:
                ans = limit
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

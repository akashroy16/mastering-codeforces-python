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
        ans = []
        p = 10
        while p + 1 <= n:
            if n % (p + 1) == 0:
                ans.append(n // (p + 1))
            p *= 10
        ans.sort()
        out.append(str(len(ans)))
        if ans:
            out.append(" ".join(map(str, ans)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

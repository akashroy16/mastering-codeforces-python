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
        k = int(data[idx + 2])
        idx += 3
        a = {int(x) for x in data[idx : idx + n] if int(x) <= k}
        idx += n
        b = {int(x) for x in data[idx : idx + m] if int(x) <= k}
        idx += m
        if len(a) >= k // 2 and len(b) >= k // 2 and len(a | b) == k:
            out.append("YES")
        else:
            out.append("NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

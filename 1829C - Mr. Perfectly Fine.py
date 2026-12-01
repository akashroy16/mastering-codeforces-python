import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    inf = 10**18
    for _ in range(t):
        n = int(data[idx])
        idx += 1
        m10 = inf
        m01 = inf
        m11 = inf
        for _ in range(n):
            m = int(data[idx])
            s = data[idx + 1]
            idx += 2
            if s == "11":
                if m < m11:
                    m11 = m
            elif s == "10":
                if m < m10:
                    m10 = m
            elif s == "01":
                if m < m01:
                    m01 = m
        ans = min(m11, m10 + m01)
        out.append("-1" if ans >= inf else str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

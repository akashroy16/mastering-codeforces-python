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
        x = int(data[idx + 1])
        m = int(data[idx + 2])
        idx += 3
        L, R = x, x
        for _ in range(m):
            l = int(data[idx])
            r = int(data[idx + 1])
            idx += 2
            if max(L, l) <= min(R, r):
                if l < L:
                    L = l
                if r > R:
                    R = r
        out.append(str(R - L + 1))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

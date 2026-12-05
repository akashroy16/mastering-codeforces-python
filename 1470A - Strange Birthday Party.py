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
        k = sorted((int(x) - 1 for x in data[idx : idx + n]), reverse=True)
        idx += n
        c = [int(x) for x in data[idx : idx + m]]
        idx += m
        cost = 0
        p = 0
        for idx_k in k:
            if p <= idx_k:
                cost += c[p]
                p += 1
            else:
                cost += c[idx_k]
        out.append(str(cost))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

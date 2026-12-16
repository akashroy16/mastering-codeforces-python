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
        neg = 0
        tot = 0
        mn = 10**18
        for _ in range(n * m):
            v = int(data[idx])
            idx += 1
            if v < 0:
                neg += 1
            av = abs(v)
            tot += av
            if av < mn:
                mn = av
        if neg % 2 == 1:
            tot -= 2 * mn
        out.append(str(tot))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

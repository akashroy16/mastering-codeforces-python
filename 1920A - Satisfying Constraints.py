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
        lo = 1
        hi = 10**18
        excl = []
        for _ in range(n):
            a = int(data[idx])
            x = int(data[idx + 1])
            idx += 2
            if a == 1:
                if x > lo:
                    lo = x
            elif a == 2:
                if x < hi:
                    hi = x
            else:
                excl.append(x)
        if lo > hi:
            out.append("0")
        else:
            bad = sum(1 for v in excl if lo <= v <= hi)
            out.append(str(hi - lo + 1 - bad))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

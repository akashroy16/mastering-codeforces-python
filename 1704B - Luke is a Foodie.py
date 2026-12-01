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
        idx += 2
        a = [int(v) for v in data[idx : idx + n]]
        idx += n
        lo = a[0] - x
        hi = a[0] + x
        changes = 0
        for v in a[1:]:
            nlo = v - x
            nhi = v + x
            if nlo > hi or nhi < lo:
                changes += 1
                lo, hi = nlo, nhi
            else:
                if nlo > lo:
                    lo = nlo
                if nhi < hi:
                    hi = nhi
        out.append(str(changes))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        k = int(data[idx + 1])
        idx += 2
        a = [int(x) for x in data[idx : idx + n]]
        idx += n
        b = [int(x) for x in data[idx : idx + n]]
        idx += n
        items = sorted(zip(a, b))
        for req, gain in items:
            if k >= req:
                k += gain
            else:
                break
        out.append(str(k))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

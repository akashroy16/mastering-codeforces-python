import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    out = []
    for i in range(1, t + 1):
        n = int(data[i])
        vals = set()
        k = 1
        while k * k <= n:
            vals.add(k * k)
            k += 1
        k = 1
        while k * k * k <= n:
            vals.add(k * k * k)
            k += 1
        out.append(str(len(vals)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

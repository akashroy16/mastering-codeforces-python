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
        a = [int(x) for x in data[idx : idx + n]]
        idx += n
        possible = True
        for i in range(n - 2):
            if a[i] < 0:
                possible = False
                break
            ops = a[i]
            a[i] -= ops
            a[i + 1] -= 2 * ops
            a[i + 2] -= ops
        if possible and a[-1] == 0 and a[-2] == 0:
            out.append("YES")
        else:
            out.append("NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

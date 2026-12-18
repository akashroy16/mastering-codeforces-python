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
        a = sorted(int(x) for x in data[idx : idx + n])
        idx += n
        if n == 1:
            out.append("YES" if a[0] == 1 else "NO")
        else:
            out.append("YES" if a[-1] - a[-2] <= 1 else "NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

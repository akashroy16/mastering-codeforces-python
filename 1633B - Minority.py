import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    out = []
    for i in range(1, t + 1):
        s = data[i]
        c0 = s.count('0')
        c1 = len(s) - c0
        if c0 != c1:
            out.append(str(min(c0, c1)))
        else:
            out.append(str(max(0, c0 - 1)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

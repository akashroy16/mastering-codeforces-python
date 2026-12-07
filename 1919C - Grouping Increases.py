import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    inf = 10**18
    for _ in range(t):
        n = int(data[idx])
        idx += 1
        a = [int(x) for x in data[idx : idx + n]]
        idx += n
        s1 = inf
        s2 = inf
        pen = 0
        for x in a:
            if s1 > s2:
                s1, s2 = s2, s1
            if x <= s1:
                s1 = x
            elif x <= s2:
                s2 = x
            else:
                s1 = x
                pen += 1
        out.append(str(pen))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

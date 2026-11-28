import sys
from math import gcd

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    q = int(data[0])
    idx = 1
    out = []
    for _ in range(q):
        s = data[idx]
        t = data[idx + 1]
        idx += 2
        ls, lt = len(s), len(t)
        l = ls * lt // gcd(ls, lt)
        s_rep = s * (l // ls)
        t_rep = t * (l // lt)
        if s_rep == t_rep:
            out.append(s_rep)
        else:
            out.append("-1")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

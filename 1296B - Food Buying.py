import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    out = []
    for i in range(1, t + 1):
        s = int(data[i])
        spent = 0
        while s >= 10:
            q, r = divmod(s, 10)
            spent += q * 10
            s = q + r
        spent += s
        out.append(str(spent))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

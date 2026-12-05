import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    q = int(data[1])
    p = sorted((int(x) for x in data[2 : 2 + n]), reverse=True)
    pref = [0] * (n + 1)
    for i in range(n):
        pref[i + 1] = pref[i] + p[i]
    idx = 2 + n
    out = []
    for _ in range(q):
        x = int(data[idx])
        y = int(data[idx + 1])
        idx += 2
        out.append(str(pref[x] - pref[x - y]))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

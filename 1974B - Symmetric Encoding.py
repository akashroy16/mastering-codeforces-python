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
        b = data[idx + 1]
        idx += 2
        r = sorted(set(b))
        m = len(r)
        mp = {r[i]: r[m - 1 - i] for i in range(m)}
        out.append("".join(mp[ch] for ch in b))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

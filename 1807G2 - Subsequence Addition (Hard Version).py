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
        c = sorted(int(x) for x in data[idx : idx + n])
        idx += n
        if c[0] != 1:
            out.append("NO")
            continue
        s = 1
        ok = True
        for x in c[1:]:
            if x > s:
                ok = False
                break
            s += x
        out.append("YES" if ok else "NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

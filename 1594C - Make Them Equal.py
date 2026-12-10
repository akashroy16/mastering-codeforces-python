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
        c = data[idx + 1]
        s = data[idx + 2]
        idx += 3
        if all(ch == c for ch in s):
            out.append("0")
            continue
        ans = -1
        for x in range(1, n + 1):
            ok = True
            for j in range(x, n + 1, x):
                if s[j - 1] != c:
                    ok = False
                    break
            if ok:
                ans = x
                break
        if ans != -1:
            out.append("1")
            out.append(str(ans))
        else:
            out.append("2")
            out.append(f"{n - 1} {n}")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

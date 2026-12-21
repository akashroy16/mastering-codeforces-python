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
        l = int(data[idx + 1])
        r = int(data[idx + 2])
        idx += 3
        ans = []
        ok = True
        for i in range(1, n + 1):
            val = (r // i) * i
            if val < l:
                ok = False
                break
            ans.append(str(val))
        if ok:
            out.append("YES")
            out.append(" ".join(ans))
        else:
            out.append("NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

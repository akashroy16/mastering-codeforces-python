import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    tc = int(data[0])
    idx = 1
    out = []
    for _ in range(tc):
        s = list(data[idx])
        t = data[idx + 1]
        idx += 2
        j = 0
        m = len(t)
        for i in range(len(s)):
            if s[i] == '?':
                if j < m:
                    s[i] = t[j]
                    j += 1
                else:
                    s[i] = 'a'
            elif j < m and s[i] == t[j]:
                j += 1
        if j == m:
            out.append("YES")
            out.append("".join(s))
        else:
            out.append("NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        s = data[idx + 1]
        idx += 2
        rev = s[::-1]
        if rev < s:
            out.append(rev + s)
        else:
            out.append(s)
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        a = data[idx : idx + n]
        idx += n
        first = {}
        ok = False
        for i, val in enumerate(a):
            if val in first:
                if i - first[val] >= 2:
                    ok = True
                    break
            else:
                first[val] = i
        out.append("YES" if ok else "NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

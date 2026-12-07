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
        p = [int(x) for x in data[idx : idx + n]]
        idx += n
        pos = [0] * (n + 1)
        for i, val in enumerate(p):
            pos[val] = i
        for i in range(n):
            target = n - i
            if p[i] != target:
                j = pos[target]
                p[i : j + 1] = reversed(p[i : j + 1])
                break
        out.append(" ".join(map(str, p)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

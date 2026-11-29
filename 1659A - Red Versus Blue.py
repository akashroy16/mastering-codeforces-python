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
        r = int(data[idx + 1])
        b = int(data[idx + 2])
        idx += 3
        parts = b + 1
        base = r // parts
        rem = r % parts
        res = []
        for i in range(parts):
            res.append('R' * (base + (1 if i < rem else 0)))
        out.append('B'.join(res))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

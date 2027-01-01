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
        x = [int(v) for v in data[idx : idx + n - 1]]
        idx += n - 1
        a = [1000]
        for v in x:
            a.append(a[-1] + v)
        out.append(" ".join(map(str, a)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        a = [int(x) for x in data[idx : idx + n]]
        idx += n
        target = a[-1]
        cur = n - 1
        while cur >= 0 and a[cur] == target:
            cur -= 1
        ops = 0
        while cur >= 0:
            ops += 1
            have = n - 1 - cur
            cur -= have
            while cur >= 0 and a[cur] == target:
                cur -= 1
        out.append(str(ops))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

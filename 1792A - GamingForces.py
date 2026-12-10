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
        h = [int(x) for x in data[idx : idx + n]]
        idx += n
        ones = h.count(1)
        out.append(str(n - ones // 2))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

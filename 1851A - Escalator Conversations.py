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
        m = int(data[idx + 1])
        k = int(data[idx + 2])
        H = int(data[idx + 3])
        idx += 4
        h = [int(x) for x in data[idx : idx + n]]
        idx += n
        cnt = 0
        for x in h:
            diff = abs(H - x)
            if diff > 0 and diff % k == 0 and diff // k < m:
                cnt += 1
        out.append(str(cnt))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

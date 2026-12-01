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
        H = int(data[idx + 1])
        M = int(data[idx + 2])
        idx += 3
        bed = H * 60 + M
        best = 1440
        for _ in range(n):
            h = int(data[idx])
            m = int(data[idx + 1])
            idx += 2
            alarm = h * 60 + m
            diff = (alarm - bed) % 1440
            if diff < best:
                best = diff
        out.append(f"{best // 60} {best % 60}")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

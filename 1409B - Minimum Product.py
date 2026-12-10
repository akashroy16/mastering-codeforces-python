import sys

def calc(a, b, x, y, n):
    da = min(n, a - x)
    a -= da
    n -= da
    db = min(n, b - y)
    b -= db
    return a * b

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        a = int(data[idx])
        b = int(data[idx + 1])
        x = int(data[idx + 2])
        y = int(data[idx + 3])
        n = int(data[idx + 4])
        idx += 5
        out.append(str(min(calc(a, b, x, y, n), calc(b, a, y, x, n))))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

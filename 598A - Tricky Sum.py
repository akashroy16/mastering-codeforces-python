import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    out = []
    for i in range(1, t + 1):
        n = int(data[i])
        total = n * (n + 1) // 2
        p = 1
        while p <= n:
            total -= 2 * p
            p <<= 1
        out.append(str(total))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

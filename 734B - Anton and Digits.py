import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    k2, k3, k5, k6 = map(int, data[:4])
    n256 = min(k2, k5, k6)
    k2 -= n256
    n32 = min(k2, k3)
    print(256 * n256 + 32 * n32)

if __name__ == '__main__':
    solve()

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    x = int(data[0])
    y = int(data[1])
    n = int(data[2])
    MOD = 10**9 + 7
    seq = [x, y, y - x, -x, -y, x - y]
    print(seq[(n - 1) % 6] % MOD)

if __name__ == '__main__':
    solve()

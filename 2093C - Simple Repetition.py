import sys

def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        x = int(data[idx])
        k = int(data[idx + 1])
        idx += 2
        if k == 1:
            out.append("YES" if is_prime(x) else "NO")
        else:
            out.append("YES" if x == 1 and k == 2 else "NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

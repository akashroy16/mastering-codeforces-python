import sys

def is_fair(n):
    temp = n
    while temp > 0:
        d = temp % 10
        if d != 0 and n % d != 0:
            return False
        temp //= 10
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
        n = int(data[idx])
        idx += 1
        while not is_fair(n):
            n += 1
        out.append(str(n))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        k = int(data[idx + 1]) - 1
        idx += 2
        if n % 2 == 0:
            out.append(str(k % n + 1))
        else:
            step = n // 2
            pos = (k + k // step) % n + 1
            out.append(str(pos))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

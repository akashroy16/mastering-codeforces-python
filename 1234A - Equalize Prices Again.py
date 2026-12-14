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
        s = sum(int(x) for x in data[idx : idx + n])
        idx += n
        out.append(str((s + n - 1) // n))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

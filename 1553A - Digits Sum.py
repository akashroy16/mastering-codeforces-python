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
        out.append(str((n + 1) // 10))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

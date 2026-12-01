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
        out.append(data[idx + 1])
        idx += 1 + n
    print("\n".join(out))

if __name__ == '__main__':
    solve()

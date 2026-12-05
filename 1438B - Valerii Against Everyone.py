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
        b = data[idx : idx + n]
        idx += n
        out.append("YES" if len(set(b)) < n else "NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

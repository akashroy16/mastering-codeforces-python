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
        k = int(data[idx + 1])
        idx += 2
        l = n - k + 1
        odds = (n + 1) // 2 - l // 2
        out.append("YES" if odds % 2 == 0 else "NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

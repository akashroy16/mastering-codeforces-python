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
        s = data[idx + 1]
        idx += 2
        dash = s.count('-')
        under = n - dash
        left = dash // 2
        right = dash - left
        out.append(str(left * right * under))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

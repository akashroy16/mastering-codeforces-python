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
        d = data[idx + 1]
        s = data[idx + 2]
        idx += 3
        pos = n
        for i in range(n):
            if s[i] < d:
                pos = i
                break
        out.append(s[:pos] + d + s[pos:])
    print("\n".join(out))

if __name__ == '__main__':
    solve()

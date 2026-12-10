import sys
import string

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    alpha = string.ascii_lowercase
    for _ in range(t):
        n = int(data[idx])
        k = int(data[idx + 1])
        idx += 2
        out.append(alpha[:k] * n)
    print("\n".join(out))

if __name__ == '__main__':
    solve()

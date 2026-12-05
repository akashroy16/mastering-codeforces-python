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
        b = int(data[idx])
        c = int(data[idx + 1])
        h = int(data[idx + 2])
        idx += 3
        fillings = c + h
        out.append(str(2 * min(b - 1, fillings) + 1))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

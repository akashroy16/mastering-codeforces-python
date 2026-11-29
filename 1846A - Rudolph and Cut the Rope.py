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
        cuts = 0
        for _ in range(n):
            a = int(data[idx])
            b = int(data[idx + 1])
            idx += 2
            if a > b:
                cuts += 1
        out.append(str(cuts))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

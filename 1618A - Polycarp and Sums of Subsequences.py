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
        b = [int(x) for x in data[idx : idx + 7]]
        idx += 7
        out.append(f"{b[0]} {b[1]} {b[6] - b[0] - b[1]}")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

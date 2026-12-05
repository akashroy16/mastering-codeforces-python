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
        x = int(data[idx])
        doors = [0, int(data[idx + 1]), int(data[idx + 2]), int(data[idx + 3])]
        idx += 4
        opened = 0
        while x != 0:
            opened += 1
            x = doors[x]
        out.append("YES" if opened == 3 else "NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

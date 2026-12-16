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
        a = int(data[idx])
        b = int(data[idx + 1])
        c = int(data[idx + 2])
        idx += 3
        p1 = "1" if a < c else "-1"
        p2 = str(b) if a * b > c else "-1"
        out.append(f"{p1} {p2}")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

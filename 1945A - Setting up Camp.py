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
        rem = (3 - b % 3) % 3
        if b > 0 and c < rem:
            out.append("-1")
            continue
        tents = a + (b + c + 2) // 3
        out.append(str(tents))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

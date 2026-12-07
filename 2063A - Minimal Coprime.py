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
        l = int(data[idx])
        r = int(data[idx + 1])
        idx += 2
        if l == 1 and r == 1:
            out.append("1")
        else:
            out.append(str(r - l))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

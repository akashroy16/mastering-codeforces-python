import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    out = []
    for i in range(1, t + 1):
        s = int(data[i])
        digits = []
        for d in range(9, 0, -1):
            if s >= d:
                digits.append(str(d))
                s -= d
        out.append("".join(reversed(digits)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

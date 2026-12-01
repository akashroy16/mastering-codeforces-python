import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    out = []
    for i in range(1, t + 1):
        s = data[i]
        if int(s[-1]) % 2 == 0:
            out.append("0")
        elif int(s[0]) % 2 == 0:
            out.append("1")
        elif any(int(c) % 2 == 0 for c in s):
            out.append("2")
        else:
            out.append("-1")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

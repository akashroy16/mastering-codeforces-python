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
        last_nz = len(s) - 1
        while s[last_nz] == '0':
            last_nz -= 1
        zeros_before = s[:last_nz].count('0')
        out.append(str(len(s) - 1 - zeros_before))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

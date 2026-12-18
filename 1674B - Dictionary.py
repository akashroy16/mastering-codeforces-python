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
        c1 = ord(s[0]) - ord('a')
        c2 = ord(s[1]) - ord('a')
        idx_num = c1 * 25 + c2 + (0 if c2 < c1 else 1)
        out.append(str(idx_num))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

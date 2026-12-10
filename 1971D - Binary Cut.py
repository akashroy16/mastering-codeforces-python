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
        pieces = 1
        has_01 = False
        for j in range(1, len(s)):
            if s[j] != s[j - 1]:
                pieces += 1
                if s[j - 1] == '0' and s[j] == '1':
                    has_01 = True
        if has_01:
            pieces -= 1
        out.append(str(pieces))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

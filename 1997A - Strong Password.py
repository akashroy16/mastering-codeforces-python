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
        s = data[idx]
        idx += 1
        pos = -1
        for i in range(len(s) - 1):
            if s[i] == s[i + 1]:
                pos = i
                break
        if pos != -1:
            ch = 'b' if s[pos] == 'a' else 'a'
            out.append(s[:pos + 1] + ch + s[pos + 1:])
        else:
            ch = 'b' if s[0] == 'a' else 'a'
            out.append(ch + s)
    print("\n".join(out))

if __name__ == '__main__':
    solve()

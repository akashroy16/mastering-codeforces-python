import sys

def weight(s):
    if s == 'M':
        return 0
    val = len(s)
    return -val if s[-1] == 'S' else val

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        w1 = weight(data[idx])
        w2 = weight(data[idx + 1])
        idx += 2
        if w1 < w2:
            out.append('<')
        elif w1 > w2:
            out.append('>')
        else:
            out.append('=')
    print("\n".join(out))

if __name__ == '__main__':
    solve()

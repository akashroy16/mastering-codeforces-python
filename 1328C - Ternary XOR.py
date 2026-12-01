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
        n = int(data[idx])
        x = data[idx + 1]
        idx += 2
        a = []
        b = []
        split = False
        for c in x:
            if not split:
                if c == '2':
                    a.append('1')
                    b.append('1')
                elif c == '0':
                    a.append('0')
                    b.append('0')
                else:
                    a.append('1')
                    b.append('0')
                    split = True
            else:
                a.append('0')
                b.append(c)
        out.append("".join(a))
        out.append("".join(b))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

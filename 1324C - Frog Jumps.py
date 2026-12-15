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
        cur = 0
        mx = 0
        for ch in s:
            if ch == 'R':
                cur = 0
            else:
                cur += 1
                if cur > mx:
                    mx = cur
        out.append(str(mx + 1))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

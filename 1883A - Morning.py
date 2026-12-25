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
        cur = 1
        ans = 0
        for ch in s:
            d = 10 if ch == '0' else int(ch)
            ans += abs(d - cur) + 1
            cur = d
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

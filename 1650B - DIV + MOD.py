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
        l = int(data[idx])
        r = int(data[idx + 1])
        a = int(data[idx + 2])
        idx += 3
        ans = r // a + r % a
        cand = (r // a) * a - 1
        if cand >= l:
            v = cand // a + cand % a
            if v > ans:
                ans = v
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

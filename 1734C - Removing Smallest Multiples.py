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
        s = data[idx + 1]
        idx += 2
        removed = bytearray(n + 1)
        ans = 0
        for k in range(1, n + 1):
            for m in range(k, n + 1, k):
                if s[m - 1] == '1':
                    break
                if not removed[m]:
                    removed[m] = 1
                    ans += k
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

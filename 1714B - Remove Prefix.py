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
        idx += 1
        a = data[idx : idx + n]
        idx += n
        seen = set()
        ans = 0
        for i in range(n - 1, -1, -1):
            if a[i] in seen:
                ans = i + 1
                break
            seen.add(a[i])
        out.append(str(ans))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        a = [(int(data[idx + i]), i + 1) for i in range(n)]
        idx += n
        a.sort(reverse=True)
        ans = [0] * (n + 1)
        total = 0
        dist = 1
        for i, (cnt, orig) in enumerate(a):
            coord = dist if i % 2 == 0 else -dist
            ans[orig] = coord
            total += 2 * dist * cnt
            if i % 2 == 1:
                dist += 1
        out.append(str(total))
        out.append(" ".join(map(str, ans)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

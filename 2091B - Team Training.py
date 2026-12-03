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
        x = int(data[idx + 1])
        idx += 2
        a = sorted((int(v) for v in data[idx : idx + n]), reverse=True)
        idx += n
        teams = 0
        cnt = 0
        for v in a:
            cnt += 1
            if cnt * v >= x:
                teams += 1
                cnt = 0
        out.append(str(teams))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

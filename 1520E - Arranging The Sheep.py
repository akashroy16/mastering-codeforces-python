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
        pos = [i for i, ch in enumerate(s) if ch == '*']
        k = len(pos)
        if k <= 1:
            out.append("0")
            continue
        adj = [pos[i] - i for i in range(k)]
        med = adj[k // 2]
        out.append(str(sum(abs(x - med) for x in adj)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

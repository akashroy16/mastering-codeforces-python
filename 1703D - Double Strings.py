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
        words = data[idx + 1 : idx + 1 + n]
        idx += 1 + n
        st = set(words)
        res = []
        for w in words:
            ok = False
            for k in range(1, len(w)):
                if w[:k] in st and w[k:] in st:
                    ok = True
                    break
            res.append('1' if ok else '0')
        out.append("".join(res))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

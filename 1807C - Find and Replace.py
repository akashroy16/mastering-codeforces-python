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
        parity = {}
        ok = True
        for i, ch in enumerate(s):
            if ch in parity:
                if parity[ch] != i % 2:
                    ok = False
                    break
            else:
                parity[ch] = i % 2
        out.append("YES" if ok else "NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

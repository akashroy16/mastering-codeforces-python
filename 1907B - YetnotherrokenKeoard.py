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
        low = []
        up = []
        keep = [True] * len(s)
        for idx_c, ch in enumerate(s):
            if ch == 'b':
                keep[idx_c] = False
                if low:
                    keep[low.pop()] = False
            elif ch == 'B':
                keep[idx_c] = False
                if up:
                    keep[up.pop()] = False
            elif ch.islower():
                low.append(idx_c)
            else:
                up.append(idx_c)
        out.append("".join(s[j] for j in range(len(s)) if keep[j]))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

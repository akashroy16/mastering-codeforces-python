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
        days = 1
        seen = set()
        for ch in s:
            if ch not in seen:
                if len(seen) == 3:
                    days += 1
                    seen = {ch}
                else:
                    seen.add(ch)
        out.append(str(days))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

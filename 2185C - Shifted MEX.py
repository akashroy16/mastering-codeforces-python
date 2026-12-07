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
        a = sorted(set(int(x) for x in data[idx : idx + n]))
        idx += n
        best = 1
        curr = 1
        for i in range(1, len(a)):
            if a[i] == a[i - 1] + 1:
                curr += 1
                if curr > best:
                    best = curr
            else:
                curr = 1
        out.append(str(best))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

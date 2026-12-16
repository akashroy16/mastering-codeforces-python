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
        a = [int(x) for x in data[idx : idx + n]]
        idx += n
        i = n - 1
        while i > 0 and a[i - 1] >= a[i]:
            i -= 1
        while i > 0 and a[i - 1] <= a[i]:
            i -= 1
        out.append(str(i))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

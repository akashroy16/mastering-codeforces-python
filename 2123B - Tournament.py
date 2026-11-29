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
        j = int(data[idx + 1]) - 1
        k = int(data[idx + 2])
        idx += 3
        a = [int(x) for x in data[idx : idx + n]]
        idx += n
        if k > 1 or a[j] == max(a):
            out.append("YES")
        else:
            out.append("NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

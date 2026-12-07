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
        m = int(data[idx + 1])
        a = data[idx + 2]
        b = data[idx + 3]
        idx += 4
        j = 0
        for ch in b:
            if j < n and ch == a[j]:
                j += 1
        out.append(str(j))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

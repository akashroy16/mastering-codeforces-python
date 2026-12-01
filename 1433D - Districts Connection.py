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
        a = data[idx : idx + n]
        idx += n
        diff = -1
        for i in range(1, n):
            if a[i] != a[0]:
                diff = i
                break
        if diff == -1:
            out.append("NO")
            continue
        out.append("YES")
        for i in range(1, n):
            if a[i] != a[0]:
                out.append(f"1 {i + 1}")
            else:
                out.append(f"{diff + 1} {i + 1}")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

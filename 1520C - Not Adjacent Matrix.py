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
        if n == 1:
            out.append("1")
        elif n == 2:
            out.append("-1")
        else:
            nums = list(range(1, n * n + 1, 2)) + list(range(2, n * n + 1, 2))
            for i in range(0, n * n, n):
                out.append(" ".join(map(str, nums[i : i + n])))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

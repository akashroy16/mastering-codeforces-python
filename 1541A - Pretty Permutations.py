import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    out = []
    for i in range(1, t + 1):
        n = int(data[i])
        arr = list(range(1, n + 1))
        for j in range(0, n - 1, 2):
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
        if n % 2 == 1:
            arr[-1], arr[-2] = arr[-2], arr[-1]
        out.append(" ".join(map(str, arr)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

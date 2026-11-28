import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    if n <= 2:
        print(n)
        return
    x = [0] * n
    h = [0] * n
    idx = 1
    for i in range(n):
        x[i] = int(data[idx])
        h[i] = int(data[idx + 1])
        idx += 2
    ans = 2
    last = x[0]
    for i in range(1, n - 1):
        if x[i] - h[i] > last:
            ans += 1
            last = x[i]
        elif x[i] + h[i] < x[i + 1]:
            ans += 1
            last = x[i] + h[i]
        else:
            last = x[i]
    print(ans)

if __name__ == '__main__':
    solve()

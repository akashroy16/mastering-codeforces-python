import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    k = int(data[1])
    x = int(data[2])
    a = sorted(int(v) for v in data[3 : 3 + n])
    gaps = []
    for i in range(1, n):
        diff = a[i] - a[i - 1]
        if diff > x:
            gaps.append((diff - 1) // x)
    gaps.sort()
    groups = len(gaps) + 1
    for g in gaps:
        if k >= g:
            k -= g
            groups -= 1
        else:
            break
    print(groups)

if __name__ == '__main__':
    solve()

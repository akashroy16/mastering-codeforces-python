import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    a = data[1 : n + 1]
    seen = set()
    res = []
    for x in reversed(a):
        if x not in seen:
            seen.add(x)
            res.append(x)
    res.reverse()
    print(len(res))
    print(" ".join(res))

if __name__ == '__main__':
    solve()

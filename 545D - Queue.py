import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    t = sorted(int(x) for x in data[1 : n + 1])
    curr = 0
    ans = 0
    for x in t:
        if curr <= x:
            ans += 1
            curr += x
    print(ans)

if __name__ == '__main__':
    solve()

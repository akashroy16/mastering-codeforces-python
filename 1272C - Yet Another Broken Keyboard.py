import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    k = int(data[1])
    s = data[2]
    allowed = set(data[3 : 3 + k])
    ans = 0
    curr = 0
    for ch in s:
        if ch in allowed:
            curr += 1
            ans += curr
        else:
            curr = 0
    print(ans)

if __name__ == '__main__':
    solve()

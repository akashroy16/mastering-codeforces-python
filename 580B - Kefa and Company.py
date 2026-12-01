import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    d = int(data[1])
    friends = []
    idx = 2
    for _ in range(n):
        friends.append((int(data[idx]), int(data[idx + 1])))
        idx += 2
    friends.sort()
    ans = 0
    curr = 0
    l = 0
    for r in range(n):
        curr += friends[r][1]
        while friends[r][0] - friends[l][0] >= d:
            curr -= friends[l][1]
            l += 1
        if curr > ans:
            ans = curr
    print(ans)

if __name__ == '__main__':
    solve()

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    s1 = data[1]
    s2 = data[2]
    moves = 0
    for i in range(n):
        d = abs(int(s1[i]) - int(s2[i]))
        moves += min(d, 10 - d)
    print(moves)

if __name__ == '__main__':
    solve()

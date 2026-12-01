import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    d = int(data[1])
    p = sorted((int(x) for x in data[2 : 2 + n]), reverse=True)
    rem = n
    teams = 0
    for x in p:
        need = d // x + 1
        if rem >= need:
            rem -= need
            teams += 1
        else:
            break
    print(teams)

if __name__ == '__main__':
    solve()

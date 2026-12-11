import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    a = [int(x) for x in data[1 : 1 + n]]
    cost = 0
    neg = 0
    zeros = 0
    for x in a:
        if x > 0:
            cost += x - 1
        elif x < 0:
            cost += -1 - x
            neg += 1
        else:
            cost += 1
            zeros += 1
    if neg % 2 == 1 and zeros == 0:
        cost += 2
    print(cost)

if __name__ == '__main__':
    solve()

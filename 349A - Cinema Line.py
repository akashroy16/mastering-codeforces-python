import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    bills = [int(x) for x in data[1 : n + 1]]
    c25 = 0
    c50 = 0
    for b in bills:
        if b == 25:
            c25 += 1
        elif b == 50:
            if c25 >= 1:
                c25 -= 1
                c50 += 1
            else:
                print("NO")
                return
        else:
            if c50 >= 1 and c25 >= 1:
                c50 -= 1
                c25 -= 1
            elif c25 >= 3:
                c25 -= 3
            else:
                print("NO")
                return
    print("YES")

if __name__ == '__main__':
    solve()

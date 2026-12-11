import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    a = data[1 : 1 + n]
    fives = a.count('5')
    zeros = n - fives
    if zeros == 0:
        print(-1)
    else:
        usable_fives = (fives // 9) * 9
        if usable_fives == 0:
            print(0)
        else:
            print("5" * usable_fives + "0" * zeros)

if __name__ == '__main__':
    solve()

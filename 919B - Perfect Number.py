import sys

def digit_sum(x):
    s = 0
    while x > 0:
        s += x % 10
        x //= 10
    return s

def solve():
    k = int(sys.stdin.readline().strip())
    cnt = 0
    curr = 19
    while True:
        if digit_sum(curr) == 10:
            cnt += 1
            if cnt == k:
                print(curr)
                return
        curr += 9

if __name__ == '__main__':
    solve()

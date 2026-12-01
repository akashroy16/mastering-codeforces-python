import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    s = data[1]
    ones = s.count('n')
    zeros = s.count('z')
    print(" ".join(["1"] * ones + ["0"] * zeros))

if __name__ == '__main__':
    solve()

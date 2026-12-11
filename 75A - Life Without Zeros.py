import sys

def nz(x):
    return int(str(x).replace('0', ''))

def solve():
    a, b = map(int, sys.stdin.read().split())
    if nz(a) + nz(b) == nz(a + b):
        print("YES")
    else:
        print("NO")

if __name__ == '__main__':
    solve()

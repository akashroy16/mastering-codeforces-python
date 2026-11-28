import sys

def solve():
    n = int(sys.stdin.readline().strip())
    for i in range(2 * n + 1):
        k = n - abs(n - i)
        spaces = "  " * (n - k)
        nums = [str(x) for x in range(k + 1)] + [str(x) for x in range(k - 1, -1, -1)]
        print(spaces + " ".join(nums))

if __name__ == '__main__':
    solve()

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    idx = 1
    for _ in range(n):
        before = int(data[idx + 1])
        after = int(data[idx + 2])
        idx += 3
        if before >= 2400 and after > before:
            print("YES")
            return
    print("NO")

if __name__ == '__main__':
    solve()

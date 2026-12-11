import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    s = data[1]
    for i in range(n - 1):
        if s[i] > s[i + 1]:
            print("YES")
            print(f"{i + 1} {i + 2}")
            return
    print("NO")

if __name__ == '__main__':
    solve()

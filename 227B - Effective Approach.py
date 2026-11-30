import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    pos = [0] * (n + 1)
    for i in range(n):
        pos[int(data[1 + i])] = i + 1
    m = int(data[1 + n])
    vasya = 0
    petya = 0
    idx = 2 + n
    for _ in range(m):
        q = int(data[idx])
        idx += 1
        p = pos[q]
        vasya += p
        petya += n - p + 1
    print(f"{vasya} {petya}")

if __name__ == '__main__':
    solve()

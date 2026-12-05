import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        n = int(data[idx])
        idx += 1
        odds = sum(1 for x in data[idx : idx + n] if int(x) % 2 == 1)
        idx += n
        out.append(str(min(odds, n - odds)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

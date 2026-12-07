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
        s = data[idx + 1]
        idx += 2
        total = sum(1 if c == '+' else -1 for c in s)
        out.append(str(abs(total)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        melodies = {s[i : i + 2] for i in range(n - 1)}
        out.append(str(len(melodies)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

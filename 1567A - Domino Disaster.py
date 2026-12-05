import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    mp = {'U': 'D', 'D': 'U', 'L': 'L', 'R': 'R'}
    for _ in range(t):
        n = int(data[idx])
        s = data[idx + 1]
        idx += 2
        out.append("".join(mp[c] for c in s))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

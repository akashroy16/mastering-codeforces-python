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
        m = int(data[idx + 1])
        k = int(data[idx + 2])
        idx += 3
        hand = n // k
        if m <= hand:
            out.append(str(m))
        else:
            rem = m - hand
            second = (rem + k - 2) // (k - 1)
            out.append(str(hand - second))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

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
        c = [int(x) for x in data[idx : idx + n]]
        idx += n
        l, r = 0, n - 1
        a_tot = 0
        b_tot = 0
        prev = 0
        moves = 0
        turn = 0
        while l <= r:
            moves += 1
            cur = 0
            if turn == 0:
                while l <= r and cur <= prev:
                    cur += c[l]
                    l += 1
                a_tot += cur
            else:
                while l <= r and cur <= prev:
                    cur += c[r]
                    r -= 1
                b_tot += cur
            prev = cur
            turn ^= 1
        out.append(f"{moves} {a_tot} {b_tot}")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

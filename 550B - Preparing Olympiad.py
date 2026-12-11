import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    l = int(data[1])
    r = int(data[2])
    x = int(data[3])
    c = [int(v) for v in data[4 : 4 + n]]
    ways = 0
    for mask in range(1 << n):
        if mask.bit_count() < 2:
            continue
        s = 0
        mn = 10**18
        mx = 0
        for i in range(n):
            if (mask >> i) & 1:
                v = c[i]
                s += v
                if v < mn:
                    mn = v
                if v > mx:
                    mx = v
        if l <= s <= r and mx - mn >= x:
            ways += 1
    print(ways)

if __name__ == '__main__':
    solve()

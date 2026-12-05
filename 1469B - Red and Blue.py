import sys

def max_pref(arr):
    best = 0
    curr = 0
    for x in arr:
        curr += x
        if curr > best:
            best = curr
    return best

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
        r = [int(x) for x in data[idx : idx + n]]
        idx += n
        m = int(data[idx])
        idx += 1
        b = [int(x) for x in data[idx : idx + m]]
        idx += m
        out.append(str(max_pref(r) + max_pref(b)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

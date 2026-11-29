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
        a = [int(x) for x in data[idx : idx + n]]
        idx += n
        k = 2
        while True:
            rems = {x % k for x in a}
            if len(rems) == 2:
                out.append(str(k))
                break
            k *= 2
    print("\n".join(out))

if __name__ == '__main__':
    solve()

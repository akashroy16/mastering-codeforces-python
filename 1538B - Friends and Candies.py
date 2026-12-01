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
        s = sum(a)
        if s % n != 0:
            out.append("-1")
        else:
            avg = s // n
            out.append(str(sum(1 for x in a if x > avg)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

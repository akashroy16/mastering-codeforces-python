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
        a = data[idx + 1 : idx + 1 + n]
        idx += 1 + n
        ones = [i for i, x in enumerate(a) if x == '1']
        if not ones:
            out.append("0")
        else:
            out.append(str(ones[-1] - ones[0] + 1 - len(ones)))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

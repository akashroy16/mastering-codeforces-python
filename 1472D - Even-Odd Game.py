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
        a = sorted((int(x) for x in data[idx : idx + n]), reverse=True)
        idx += n
        diff = 0
        for i, val in enumerate(a):
            if i % 2 == 0:
                if val % 2 == 0:
                    diff += val
            else:
                if val % 2 == 1:
                    diff -= val
        if diff > 0:
            out.append("Alice")
        elif diff < 0:
            out.append("Bob")
        else:
            out.append("Tie")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

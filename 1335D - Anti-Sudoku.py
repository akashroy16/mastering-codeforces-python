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
        for _ in range(9):
            row = list(data[idx])
            idx += 1
            for j in range(9):
                if row[j] == '1':
                    row[j] = '2'
            out.append("".join(row))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

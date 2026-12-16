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
        k = int(data[idx + 1])
        idx += 2
        if n % 2 == 1:
            out.append(f"1 {n // 2} {n // 2}")
        elif n % 4 == 0:
            out.append(f"{n // 2} {n // 4} {n // 4}")
        else:
            out.append(f"2 {n // 2 - 1} {n // 2 - 1}")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

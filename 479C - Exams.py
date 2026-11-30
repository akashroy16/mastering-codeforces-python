import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    exams = []
    idx = 1
    for _ in range(n):
        exams.append((int(data[idx]), int(data[idx + 1])))
        idx += 2
    exams.sort()
    last = 0
    for a, b in exams:
        if b >= last:
            last = b
        else:
            last = a
    print(last)

if __name__ == '__main__':
    solve()

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    q = int(data[1])
    a = [int(x) for x in data[2 : 2 + n]]
    idx = 2 + n
    ver = [0] * n
    cur_ver = 0
    global_val = 0
    total = sum(a)
    out = []
    for _ in range(q):
        tp = int(data[idx])
        if tp == 1:
            i = int(data[idx + 1]) - 1
            x = int(data[idx + 2])
            idx += 3
            prev = a[i] if ver[i] == cur_ver else global_val
            total += x - prev
            a[i] = x
            ver[i] = cur_ver
        else:
            x = int(data[idx + 1])
            idx += 2
            cur_ver += 1
            global_val = x
            total = n * x
        out.append(str(total))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

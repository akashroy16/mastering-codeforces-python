import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    d = int(data[0])
    sum_time = int(data[1])
    mn = []
    mx = []
    idx = 2
    for _ in range(d):
        mn.append(int(data[idx]))
        mx.append(int(data[idx + 1]))
        idx += 2
    s_mn = sum(mn)
    s_mx = sum(mx)
    if s_mn <= sum_time <= s_mx:
        print("YES")
        rem = sum_time - s_mn
        res = []
        for i in range(d):
            add = min(rem, mx[i] - mn[i])
            res.append(str(mn[i] + add))
            rem -= add
        print(" ".join(res))
    else:
        print("NO")

if __name__ == '__main__':
    solve()

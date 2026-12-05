import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    k = int(data[1])
    q = int(data[2])
    MAX = 200002
    diff = [0] * MAX
    idx = 3
    for _ in range(n):
        l = int(data[idx])
        r = int(data[idx + 1])
        idx += 2
        diff[l] += 1
        diff[r + 1] -= 1
    pref = [0] * MAX
    curr = 0
    for i in range(1, MAX):
        curr += diff[i]
        pref[i] = pref[i - 1] + (1 if curr >= k else 0)
    out = []
    for _ in range(q):
        a = int(data[idx])
        b = int(data[idx + 1])
        idx += 2
        out.append(str(pref[b] - pref[a - 1]))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

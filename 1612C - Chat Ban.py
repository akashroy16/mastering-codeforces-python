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
        k = int(data[idx])
        x = int(data[idx + 1])
        idx += 2
        total = k * k
        if x >= total:
            out.append(str(2 * k - 1))
            continue
        inc_sum = k * (k + 1) // 2
        if x <= inc_sum:
            lo, hi = 1, k
            ans = 1
            while lo <= hi:
                mid = (lo + hi) // 2
                if mid * (mid + 1) // 2 >= x:
                    ans = mid
                    hi = mid - 1
                else:
                    lo = mid + 1
            out.append(str(ans))
        else:
            rem = total - x
            lo, hi = 1, k - 1
            drop = 0
            while lo <= hi:
                mid = (lo + hi) // 2
                if mid * (mid + 1) // 2 <= rem:
                    drop = mid
                    lo = mid + 1
                else:
                    hi = mid - 1
            out.append(str(2 * k - 1 - drop))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

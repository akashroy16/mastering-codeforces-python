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
        m = int(data[idx])
        idx += 1
        for _ in range(m):
            s = data[idx]
            idx += 1
            if len(s) != n:
                out.append("NO")
                continue
            num_to_ch = {}
            ch_to_num = {}
            ok = True
            for num, ch in zip(a, s):
                if num in num_to_ch and num_to_ch[num] != ch:
                    ok = False
                    break
                if ch in ch_to_num and ch_to_num[ch] != num:
                    ok = False
                    break
                num_to_ch[num] = ch
                ch_to_num[ch] = num
            out.append("YES" if ok else "NO")
    print("\n".join(out))

if __name__ == '__main__':
    solve()

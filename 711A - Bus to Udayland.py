import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    rows = data[1 : 1 + n]
    found = False
    res = []
    for r in rows:
        if not found and "OO" in r:
            r = r.replace("OO", "++", 1)
            found = True
        res.append(r)
    if found:
        print("YES")
        print("\n".join(res))
    else:
        print("NO")

if __name__ == '__main__':
    solve()

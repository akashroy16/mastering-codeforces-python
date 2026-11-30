import sys

def solve():
    s = sys.stdin.readline().strip()
    n = len(s)
    for i in range(n):
        v1 = int(s[i])
        if v1 % 8 == 0:
            print("YES")
            print(v1)
            return
        for j in range(i + 1, n):
            v2 = v1 * 10 + int(s[j])
            if v2 % 8 == 0:
                print("YES")
                print(v2)
                return
            for k in range(j + 1, n):
                v3 = v2 * 10 + int(s[k])
                if v3 % 8 == 0:
                    print("YES")
                    print(v3)
                    return
    print("NO")

if __name__ == '__main__':
    solve()

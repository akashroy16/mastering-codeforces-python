import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    m = int(data[1])
    size = 1 << n
    tree = [0] * (2 * size)
    for i in range(size):
        tree[size + i] = int(data[2 + i])
    op_or = True
    level_start = size >> 1
    while level_start > 0:
        for i in range(level_start, level_start << 1):
            if op_or:
                tree[i] = tree[2 * i] | tree[2 * i + 1]
            else:
                tree[i] = tree[2 * i] ^ tree[2 * i + 1]
        op_or = not op_or
        level_start >>= 1
    idx = 2 + size
    out = []
    for _ in range(m):
        p = int(data[idx]) - 1
        b = int(data[idx + 1])
        idx += 2
        pos = size + p
        tree[pos] = b
        op_or = True
        pos >>= 1
        while pos > 0:
            if op_or:
                tree[pos] = tree[2 * pos] | tree[2 * pos + 1]
            else:
                tree[pos] = tree[2 * pos] ^ tree[2 * pos + 1]
            op_or = not op_or
            pos >>= 1
        out.append(str(tree[1]))
    print("\n".join(out))

if __name__ == '__main__':
    solve()

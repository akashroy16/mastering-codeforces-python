import sys
import heapq

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    a = [int(x) for x in data[1 : n + 1]]
    hp = []
    health = 0
    for x in a:
        health += x
        heapq.heappush(hp, x)
        if health < 0:
            health -= heapq.heappop(hp)
    print(len(hp))

if __name__ == '__main__':
    solve()

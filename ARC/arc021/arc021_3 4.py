#55点解法
import heapq

K = int(input())
N = int(input())

A = [0] * N
D = [0] * N
for i in range(N):
    A[i], D[i] = map(int, input().split())

ans = 0
q = [(A[i], i) for i in range(N)]
heapq.heapify(q)
for _ in range(K):
    a, i = heapq.heappop(q)
    ans += a
    heapq.heappush(q, (a + D[i], i))

print(ans)
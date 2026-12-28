import heapq

N, K = map(int, input().split())
A = list(map(int, input().split()))

q = []
for i in range(N):
    heapq.heappush(q, A[i])

ans = []
while True:
    s = heapq.heappop(q)
    if len(ans) == 0 or ans[-1] != s:
        ans.append(s)
        if len(ans) == K:
            break
    
        for i in range(N):
            heapq.heappush(q, s + A[i])

print(ans[-1])
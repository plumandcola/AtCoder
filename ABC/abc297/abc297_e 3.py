import bisect

N, K = map(int, input().split())
A = sorted(map(int, input().split()))

ans = [float("inf")] * (K+1)
ans[0] = 0
for i in range(1, K+1):
    for j in range(N):
        k = bisect.bisect_right(ans, ans[i-1] - A[j]) #ans[k] + A[j] > ans[i-1]となる最小のk
        ans[i] = min(ans[i], ans[k] + A[j])

print(ans[K])
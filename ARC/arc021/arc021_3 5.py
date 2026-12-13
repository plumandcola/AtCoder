#100点解法
K = int(input())
N = int(input())

A = [0] * N
D = [0] * N
for i in range(N):
    A[i], D[i] = map(int, input().split())

#K回目の増築に必要な価格を二分探索
l = 0
r = 200000000000
while r - l > 1:
    mid = (l + r) // 2
    if sum(max(0, (mid - A[i]) // D[i] + 1) for i in range(N)) >= K:
        r = mid
    else:
        l = mid

ans = 0
for i in range(N):
    #K回目の増築に必要な価格が並ぶことがあるので、いったん最高額の直前まで足す
    t = max(0, (l - A[i]) // D[i] + 1) #建物iを増築した回数
    ans += (A[i] + A[i] + (t-1) * D[i]) * t // 2
    K -= t

#最高額の分を足す
ans += K * (l+1)

print(ans)
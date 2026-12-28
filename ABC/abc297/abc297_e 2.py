def check(x: int) -> bool:
    s = [0]
    prices = {0}
    while s and len(prices) <= K:
        v = s.pop()
        for i in range(N):
            if v + A[i] in prices: continue
            if v + A[i] > x: break
            prices.add(v + A[i])
            s.append(v + A[i])

    return len(prices) > K


N, K = map(int, input().split())
A = sorted(map(int, input().split()))

l = 0
r = max(A) * K + 1
while r - l > 1:
    mid = (l + r) // 2
    if check(mid):
        r = mid
    else:
        l = mid

print(r)
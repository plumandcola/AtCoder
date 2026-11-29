N, x = map(int, input().split())
a = list(map(int, input().split()))

ans = max(0, a[0] - x)
a[0] = min(a[0], x)
for i in range(N-1):
    if a[i] + a[i+1] > x:
        ans += a[i+1] - (x - a[i])
        a[i+1] = x - a[i]

print(ans)
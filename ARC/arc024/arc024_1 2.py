from collections import Counter

L, R = map(int, input().split())
l = Counter(map(int, input().split()))
r = Counter(map(int, input().split()))

ans = 0
for i in range(10, 41):
    ans += min(l[i], r[i])

print(ans)
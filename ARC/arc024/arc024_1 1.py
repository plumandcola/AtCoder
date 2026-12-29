L, R = map(int, input().split())
l = sorted(map(int, input().split()))
r = sorted(map(int, input().split()))

ans = 0
i = 0
j = 0
while i < L and j < R:
    if l[i] == r[j]:
        ans += 1
        i += 1
        j += 1
    elif l[i] > r[j]:
        j += 1
    elif l[i] < r[j]:
        i += 1

print(ans)
n = int(input())
a = list(map(int, input().split()))

ans1 = 0 #第1項を正にして条件を満たすために必要な操作回数の最小値
s = 0 #第i項までの和
for i in range(n):
    if i % 2 == 0:
        ans1 += 0 if s + a[i] > 0 else 1 - (s + a[i])
        s = s + a[i] if s + a[i] > 0 else 1
    elif i % 2 == 1:
        ans1 += 0 if s + a[i] < 0 else (s + a[i]) + 1
        s = s + a[i] if s + a[i] < 0 else -1

ans2 = 0 #第1項を負にして条件を満たすために必要な操作回数の最小値
s = 0 #第i項までの和
for i in range(n):
    if i % 2 == 0:
        ans2 += 0 if s + a[i] < 0 else (s + a[i]) + 1
        s = s + a[i] if s + a[i] < 0 else -1
    elif i % 2 == 1:
        ans2 += 0 if s + a[i] > 0 else 1 - (s + a[i])
        s = s + a[i] if s + a[i] > 0 else 1

print(min(ans1, ans2))
X = int(input())

#二分探索
l = 0
r = 50000
while r - l > 1:
    mid = (l + r) // 2
    if mid * (mid + 1) // 2 >= X:
        r = mid
    else:
        l = mid

print(r)
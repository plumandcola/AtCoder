N = int(input())

#二分探索
l = 1
r = N
while r - l > 1:
    mid = (l + r) // 2
    print("?", mid)
    if input() == "0": #midよりも右側に少なくとも1つの境目があるはず
        l = mid
    else: #midよりも左側に少なくとも1つの境目があるはず
        r = mid

print("!", l)
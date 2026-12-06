from collections import Counter

n, c = map(int, input().split())
a = [int(input()) for _ in range(n)]

count1 = sorted(((num, color) for color, num in Counter(a[::2]).items()), reverse=True)
count2 = sorted(((num, color) for color, num in Counter(a[1::2]).items()), reverse=True)

if count1[0][1] != count2[0][1]:
    print(((n - n//2) - count1[0][0] + (n//2) - count2[0][0]) * c)
else:
    if len(count1) == 1: count1.append((0, -1))
    if len(count2) == 1: count2.append((0, -1))
    print(min((n - n//2) - count1[0][0] + (n//2) - count2[1][0], (n - n//2) - count1[1][0] + (n//2) - count2[0][0]) * c)
    #a[0], a[2], ...のうち最大勢力に合わせる vs a[1], a[3], ...のうち最大勢力に合わせる

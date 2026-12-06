from collections import Counter

N = int(input())
A = Counter(map(int, input().split()))
mod = 1000000007

ans = True
if N % 2 == 1:
    if A[0] != 1:
        ans = False
    for i in range(2, N, 2):
        if A[i] != 2:
            ans = False
elif N % 2 == 0:
    for i in range(1, N, 2):
        if A[i] != 2:
            ans = False

if ans == False:
    print(0)
else:
    print(pow(2, N // 2, mod))

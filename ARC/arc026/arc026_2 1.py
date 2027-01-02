#50点解法
N = int(input())

s = 0
for i in range(1, N):
    if N % i == 0:
        s += i

if s == N:
    print("Perfect")
elif s < N:
    print("Deficient")
else:
    print("Abundant")

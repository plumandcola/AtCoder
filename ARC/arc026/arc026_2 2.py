N = int(input())

s = 0
i = 1
while i * i <= N:
    if N % i == 0:
        s += i
        if i != N//i:
            s += N//i
    i += 1

if s == 2*N:
    print("Perfect")
elif s < 2*N:
    print("Deficient")
else:
    print("Abundant")

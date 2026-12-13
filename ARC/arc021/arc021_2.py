L = int(input())

A = [0] * L
for i in range(L-1):
    B = int(input())
    A[i+1] = A[i] ^ B

if A[0] ^ A[L-1] == int(input()):
    print(*A, sep="\n")
else:
    print(-1)

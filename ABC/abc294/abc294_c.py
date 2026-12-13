N, M = map(int, input().split())

A = list(map(int, input().split()))
B = list(map(int, input().split()))

ans_A = [-1] * N
ans_B = [-1] * M

i = 0 #Aのインデックス
j = 0 #Bのインデックス
k = 1 #Cのインデックス
while i < N or j < M:
    if j == M or (i < N and A[i] < B[j]):
        ans_A[i] = k
        i += 1
    else:
        ans_B[j] = k
        j += 1

    k += 1

print(*ans_A)
print(*ans_B)
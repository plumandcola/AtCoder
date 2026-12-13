L, N_1, N_2 = map(int, input().split())
A = [tuple(map(int, input().split())) for _ in range(N_1)]
B = [tuple(map(int, input().split())) for _ in range(N_2)]

ans = 0
i = 0 #Aのインデックス
L_A = 0 #今見ているAのブロックの左端
j = 0 #Bのインデックス
L_B = 0 #今見ているBのブロックの左端
while i < N_1 and j < N_2:
    if A[i][0] == B[j][0]:
        ans += min(L_A + A[i][1], L_B + B[j][1]) - max(L_A, L_B)

    if L_A + A[i][1] < L_B + B[j][1]:
        L_A += A[i][1]
        i += 1
    else:
        L_B += B[j][1]
        j += 1

print(ans)
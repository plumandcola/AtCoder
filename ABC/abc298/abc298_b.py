N = int(input())
A = [list(map(int, input().split())) for _ in range(N)]
B = [list(map(int, input().split())) for _ in range(N)]

for _ in range(4):
    flag = True
    for i in range(N):
        for j in range(N):
            if A[i][j] == 1 and B[i][j] == 0:
                flag = False
    
    if flag:
        print("Yes")
        break

    A = [[A[N-j-1][i] for j in range(N)] for i in range(N)]

else:
    print("No")

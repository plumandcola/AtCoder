#60点解法
R, C, D = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(R)]

possible = [[[False] * C for i in range(R)] for t in range(D+1)]
"""possible[t][i][j] := t回移動した後に(i, j)にいることができるかどうか"""
possible[0][0][0] = True

for t in range(D):
    for i in range(R):
        for j in range(C):
            if possible[t][i][j] == True:
                if i-1 >= 0:
                    possible[t+1][i-1][j] = True
                if i+1 < R:
                    possible[t+1][i+1][j] = True
                if j-1 >= 0:
                    possible[t+1][i][j-1] = True
                if j+1 < C:
                    possible[t+1][i][j+1] = True

ans = 0
for i in range(R):
    for j in range(C):
        if possible[D][i][j] == True:
            ans = max(ans, A[i][j])

print(ans)
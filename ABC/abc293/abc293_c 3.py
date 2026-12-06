import itertools

H, W = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]

ans = 0
for c in itertools.combinations(range(H+W-2), H-1): #H+W-2回の移動のうち、下へ移動する回数目
    h = 0
    w = 0
    visited = [A[0][0]]
    for i in range(H+W-2):
        if i in c: h += 1
        else: w += 1

        if A[h][w] in visited: break
        else: visited.append(A[h][w])
    else:
        ans += 1

print(ans)
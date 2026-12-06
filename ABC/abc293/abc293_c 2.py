H, W = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]

ans = 0
for b in range(1 << (H+W-2)): #bの下からi桁目が0なら右、1なら下へ移動
    if b.bit_count() != H-1: continue

    h = 0
    w = 0
    visited = [A[0][0]]
    for i in range(H+W-2):
        if (b >> i) & 1: h += 1
        else: w += 1

        if A[h][w] in visited: break
        else: visited.append(A[h][w])
    else:
        ans += 1

print(ans)
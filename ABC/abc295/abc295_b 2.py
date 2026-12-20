R, C = map(int, input().split())
B = [input() for _ in range(R)]

s = [[0] * 80 for _ in range(80)]
"""s[x][y] := x=r+c, y=r-cとして、(r, c)に届く爆弾の数のいもす法"""
offset = 30 #負になりうるのをずらす分

for i in range(R):
    for j in range(C):
        if B[i][j] != '.' and B[i][j] != '#':
            x = i + j + offset
            y = i - j + offset
            b = int(B[i][j])
            s[x - b][y - b] += 1 #(i-b, j)
            s[x - b][y + b + 1] -= 1 #(i, j-b)
            s[x + b + 1][y - b] -= 1 #(i, j+b)
            s[x + b + 1][y + b + 1] += 1 #(i+b, j)

for x in range(79):
    for y in range(79):
        s[x+1][y+1] += s[x+1][y] + s[x][y+1] - s[x][y]

for i in range(R):
    for j in range(C):
        if B[i][j] == '#' and s[i + j + offset][i - j + offset] == 0:
            print('#', end="")
        else:
            print('.', end="")
    print() #改行

R, C = map(int, input().split())
B = [input() for _ in range(R)]

ans = [list(B[i]) for i in range(R)]
for r in range(R):
    for c in range(C):
        if B[r][c] == '.' or B[r][c] == '#': continue

        d = int(B[r][c])
        for i in range(R):
            for j in range(C):
                if abs(r-i) + abs(c-j) <= d:
                    ans[i][j] = '.'

for i in range(R):
    print("".join(ans[i]))

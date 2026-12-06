n, c = map(int, input().split())
a = [int(input()) for _ in range(n)]

ans = float("inf")
for i in range(1, 11):
    for j in range(1, 11):
        if i == j: continue

        ans = min(ans, sum(a[k] != [i, j][k % 2] for k in range(n)))
        #a[0], a[2], ...の色をiに、a[1], a[3], ...の色をjにするのに必要な合計費用

print(ans * c)
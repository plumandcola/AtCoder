N, W = map(int, input().split())

w = [0] * N
v = [0] * N
items = [[] for _ in range(4)] #items[i] := w - w_1 = iの物の価値のlist
for i in range(N):
    w[i], v[i] = map(int, input().split())
    items[w[i] - w[0]].append(v[i])

for i in range(4):
    items[i].sort(reverse=True)

ans = 0
for i in range(len(items[0]) + 1): #w - w_1 = 0の物をi個入れる
    for j in range(len(items[1]) + 1): #w - w_1 = 1の物をj個入れる
        for k in range(len(items[2]) + 1): #w - w_1 = 2の物をk個入れる
            for l in range(len(items[3]) + 1): #w - w_1 = 3の物をl個入れる
                if w[0] * i + (w[0] + 1) * j + (w[0] + 2) * k + (w[0] + 3) * l > W: continue

                ans = max(ans, sum(items[0][:i]) + sum(items[1][:j]) + sum(items[2][:k]) + sum(items[3][:l]))

print(ans)
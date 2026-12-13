N, Q = map(int, input().split())
visited = [False] * (N+1) #人iが受付に行ったかどうか
ans = 1 #すでに受付に呼ばれているが受付に行っていない人
for _ in range(Q):
    event = list(map(int, input().split()))
    match event[0]:
        case 2:
            x = event[1]
            visited[x] = True
        case 3:
            while visited[ans] == True:
                ans += 1
            print(ans)

#99点解法
N = int(input())
A = list(map(int, input().split()))

ans = 0
for l in range(N):
    r = l
    count = [0] * 100001
    while r < N and count[A[r]] == 0:
        count[A[r]] += 1
        r += 1
    
    ans = max(ans, r - l)

print(ans)
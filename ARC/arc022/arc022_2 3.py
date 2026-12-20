#100点解法
N = int(input())
A = list(map(int, input().split()))

ans = 0
l = 0
r = 0
flavor = set()
while l < N:
    while r < N and A[r] not in flavor:
        flavor.add(A[r])
        r += 1
    
    ans = max(ans, r - l)

    if r == N:
        break
    else:
        while A[l] != A[r]:
            flavor.remove(A[l])
            l += 1
        l += 1
        r += 1

print(ans)
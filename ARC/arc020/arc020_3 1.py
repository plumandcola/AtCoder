#20点解法
N = int(input())

a = [0] * N
L = [0] * N
for i in range(N):
    a[i], L[i] = map(int, input().split())

B = int(input())

ans = 0
for i in range(N):
    for j in range(L[i]):
        ans = (ans * pow(10, len(str(a[i])), B) + a[i]) % B

print(ans)
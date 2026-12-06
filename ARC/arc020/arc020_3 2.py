#99点解法
N = int(input())

a = [0] * N
L = [0] * N
for i in range(N):
    a[i], L[i] = map(int, input().split())

B = int(input())

ans = 0
for i in range(N):
    n = len(str(a[i])) #a[i]の桁数
    r = pow(10, n, B) #公比

    ans *= pow(10, n * L[i], B) #桁を左にずらす
    ans %= B
    ans += a[i] * (pow(r, L[i], B) - 1) % B * pow(r-1, B-2, B) % B #a[i]をL[i]個つなげた数を足す
    ans %= B

print(ans)
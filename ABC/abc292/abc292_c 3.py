N = int(input())

spf = list(range(N)) #spf = smallest prime factor = 最小素因数
p = 2
while p * p < N:
    for i in range(p * p, N, p):
        spf[i] = min(spf[i], p)
    p += 1

f = [0] * N #f[n] := nの約数の個数(←乗法的関数)
f[1] = 1
for n in range(2, N):
    p = spf[n]
    m = n
    e = 0 #nをspf[n]で割れる回数
    while m % p == 0:
        m //= p
        e += 1

    f[n] = f[m] * (e+1)

print(sum(f[i] * f[N-i] for i in range(1, N)))
D = list(map(int, input().split()))
J = list(map(int, input().split()))

ans = 0
for b in range(1 << 7):
    s = 0
    for i in range(7):
        if (b >> i) & 1 == 0:
            s += D[i]
        else:
            s += J[i]
    
    ans = max(ans, s)

print(ans)
N = int(input())
S = input()

ans = "No"

#男女男…の順に並んでいるか判定
for i in range(N):
    if i%2 == 0:
        if S[i] == 'F':
            break
    else:
        if S[i] == 'M':
            break
else: #男女が交互に並んでいる
    ans = "Yes"

#女男女…の順に並んでいるか判定
for i in range(N):
    if i%2 == 0:
        if S[i] == 'M':
            break
    else:
        if S[i] == 'F':
            break
else: #男女が交互に並んでいる
    ans = "Yes"

print(ans)
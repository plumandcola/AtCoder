x = 0
ans = 0
N = int(input())
for c in input():
    if c == 'I':
        x += 1
        ans = max(ans, x)
    elif c == 'D':
        x -= 1

print(ans)
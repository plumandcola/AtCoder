N = int(input())

ans = "out"
is_in = False
for c in input():
    if c == '|':
        is_in ^= True
    if c == '*' and is_in:
        ans = "in"

print(ans)
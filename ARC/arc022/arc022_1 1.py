S = input().lower()

n = len(S)
i = 0
while i < n and S[i] != 'i':
    i += 1

while i < n and S[i] != 'c':
    i += 1

while i < n and S[i] != 't':
    i += 1

print("YES" if i < n else "NO")
from collections import defaultdict

indices = defaultdict(list)
for i, c in enumerate(input()):
    indices[c].append(i)

ans = "Yes"

x, y = indices['B']
if (y - x) % 2 == 0:
    ans = "No"

x, y = indices['R']
z = indices['K'][0]
if not x < z < y:
    ans = "No"

print(ans)
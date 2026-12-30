N = int(input())

Good = False
Poor = False
for c in input():
    match c:
        case 'o':
            Good = True
        case 'x':
            Poor = True

print("Yes" if Good and not Poor else "No")
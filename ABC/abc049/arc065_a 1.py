S = input()

i = len(S)
while True:
    if i >= 5 and S[i-5 : i] == "dream":
        i -= 5
    elif i >= 7 and S[i-7 : i] == "dreamer":
        i -= 7
    elif i >= 5 and S[i-5 : i] == "erase":
        i -= 5
    elif i >= 6 and S[i-6 : i] == "eraser":
        i -= 6
    else:
        break

print("YES" if i == 0 else "NO")
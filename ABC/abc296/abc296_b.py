for i in range(8, 0, -1):
    for j, c in enumerate(input()):
        if c == '*':
            print(chr(ord('a') + j), end="")
            print(i)

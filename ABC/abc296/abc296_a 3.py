import re

N = int(input())
S = input()

print("Yes" if re.fullmatch(r"(MF)*M?", S) or re.fullmatch(r"(FM)*F?", S) else "No")
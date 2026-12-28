import re

S = input()

print("Yes" if re.search(r"B(..)*B", S) and re.search(r"R.*K.*R", S) else "No")
import re

S = input()

print("YES" if re.fullmatch(r"(dream|dreamer|erase|eraser)+", S) else "NO")
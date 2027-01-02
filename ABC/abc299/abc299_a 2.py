import re

N = int(input())

print("in" if re.search(r"\|\.*\*\.*\|", input()) else "out")
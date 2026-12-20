ans = 0
count = [0] * (1 << 10) #count[b] := ビット列bで表される集合に含まれる数字が、Sのi文字目までに奇数個含まれるようなiの個数
b = 0
count[b] += 1
for c in input():
    b ^= 1 << int(c)
    ans += count[b]
    count[b] += 1

print(ans)
import sys
sys.setrecursionlimit(10000000)

def calc_ans(i: int, s: int, ans: int) -> int:
    """i: 何番目の数まで見たか, s: それまでの和, ans: それまでの操作回数"""
    if i == n: #最後まで見た
        return ans
    
    elif i == 0:
        if a[0] > 0: #第1項をa[0]のままにするか-1にするか
            return min(calc_ans(i+1, a[0], ans), calc_ans(i+1, -1, ans + a[0] + 1))
        elif a[0] < 0: #第1項をa[0]のままにするか1にするか
            return min(calc_ans(i+1, a[0], ans), calc_ans(i+1, 1, ans - a[0] + 1))
        elif a[0] == 0: #第1項を1にするか-1にするか
            return min(calc_ans(i+1, 1, ans + 1), calc_ans(i+1, -1, ans + 1))
    
    else:
        if s > 0: #次の和は負にする
            if s + a[i] >= 0:
                return calc_ans(i+1, -1, ans + s + a[i] + 1)
            else: #次の和がもともと負
                return calc_ans(i+1, s + a[i], ans)
        elif s < 0: #次の和は正にする
            if s + a[i] <= 0:
                return calc_ans(i+1, 1, ans - s - a[i] + 1)
            else: #次の和がもともと正
                return calc_ans(i+1, s + a[i], ans)


n = int(input())
a = list(map(int, input().split()))

print(calc_ans(0, 0, 0))
class SegmentTree:
    def __init__(self, N: int, func, ide_ele):
        self.N = N
        self.n = (self.N - 1).bit_length()
        self.size = 1 << self.n
        self.func = func
        self.ide_ele = ide_ele
        self.tree = [self.ide_ele] * (self.size << 1)
        self.l = 0
        self.r = 0

    def update(self, pos: int, x: int):
        """pos (0 ≤ pos < N)番目の値をxに更新"""
        pos += self.size
        self.tree[pos] = (x, 10)
        pos >>= 1
        while pos > 0:
            self.tree[pos] = self.func(self.tree[pos << 1], self.tree[pos << 1 | 1])
            pos >>= 1

    def append(self, x: int):
        self.update(self.r, x)
        self.r += 1

    def popleft(self):
        self.l += 1

    def query(self) -> int:
        l = self.l + self.size
        r = self.r + self.size
        value_l = self.ide_ele
        value_r = self.ide_ele
        while l != r:
            if l & 1:
                value_l = self.func(value_l, self.tree[l])
                l += 1
            if r & 1:
                r -= 1
                value_r = self.func(self.tree[r], value_r)
            l >>= 1
            r >>= 1
        return self.func(value_l, value_r)


def op(x: tuple[int], y: tuple[int]) -> tuple[int]:
    val = (x[0] * y[1] + y[0]) % mod
    pow_10 = x[1] * y[1] % mod
    return (val, pow_10)


Q = int(input())
mod = 998244353

st = SegmentTree(Q, op, (0, 1))
st.append(1)
for _ in range(Q):
    query = list(map(int, input().split()))
    match query[0]:
        case 1:
            x = query[1]
            st.append(x)
        case 2:
            st.popleft()
        case 3:
            print(st.query()[0])

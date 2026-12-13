import sys
sys.setrecursionlimit(10000000)


class SegmentTree:
    def __init__(self, A: list[int], func, ide_ele):
        self.N = len(A)
        self.n = (self.N - 1).bit_length()
        self.size = 1 << self.n
        self.func = func
        self.ide_ele = ide_ele
        self.tree = [self.ide_ele] * (self.size << 1)
        self.tree[self.size : self.size + self.N] = A[:]
        for pos in range(self.size - 1, 0, -1):
            self.tree[pos] = self.func(self.tree[pos << 1], self.tree[pos << 1 | 1])

    def update(self, pos: int, x: int):
        """pos (0 ≤ pos < N)番目の値をxに更新"""
        pos += self.size
        self.tree[pos] = x
        pos >>= 1
        while pos > 0:
            self.tree[pos] = self.func(self.tree[pos << 1], self.tree[pos << 1 | 1])
            pos >>= 1

    def query(self, l: int, r: int) -> int:
        """[l, r) (0 ≤ l < N, 1 ≤ r ≤ N)のfuncを求める"""
        l += self.size
        r += self.size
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


N = int(input())

g = [[] for _ in range(N)]
for i in range(N-1):
    u, v, w = map(int, input().split())
    g[u-1].append((v-1, w, i))
    g[v-1].append((u-1, w, i))


l_vertices = [0] * N #頂点iを初めて通る時のtour_edgesのインデックス
r_vertices = [0] * N #頂点iを最後に通る時のtour_edgesのインデックス
depth = [0] * N #頂点iの、根からの深さ
l_edges = [0] * (N-1) #辺iを1回目に通る時のtour_edgesのインデックス
r_edges = [0] * (N-1) #辺iを2回目に通る時のtour_edgesのインデックス
tour_edges = []
tour_vertices = []

def dfs(v: int, p: int):
    l_vertices[v] = len(tour_edges)
    tour_vertices.append((depth[v], v))
    for u, w, i in g[v]:
        if u != p:
            l_edges[i] = len(tour_edges)
            tour_edges.append(w)
            depth[u] = depth[v] + 1
            dfs(u, v)
            tour_vertices.append((depth[v], v))
            r_edges[i] = len(tour_edges)
            tour_edges.append(-w)
    r_vertices[v] = len(tour_edges)

dfs(0, -1)

st_edegs = SegmentTree(tour_edges, lambda x, y: x+y, 0)
st_vertices = SegmentTree(tour_vertices, min, (float("inf"), float("inf")))


Q = int(input())
for _ in range(Q):
    query = list(map(int, input().split()))
    match query[0]:
        case 1:
            i = query[1] - 1
            w = query[2]
            st_edegs.update(l_edges[i], w)
            st_edegs.update(r_edges[i], -w)
        case 2:
            u = query[1] - 1
            v = query[2] - 1

            if l_vertices[v] < l_vertices[u]: u, v = v, u

            p = st_vertices.query(l_vertices[u], l_vertices[v] + 1)[1]

            print(st_edegs.query(0, l_vertices[u]) + st_edegs.query(0, l_vertices[v]) - 2 * st_edegs.query(0, l_vertices[p]))

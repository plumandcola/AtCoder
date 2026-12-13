#include <bits/stdc++.h>
using namespace std;

using tiii = tuple<int, int, int>;

int main() {
    int N, M, a, b, c, INF = 1 << 30;
    cin >> N >> M;

    vector<vector<tiii>> g(N);
    for (int i = 0; i < M; i++) {
        cin >> a >> b >> c;
        g[a-1].push_back({b-1, c, i});
        g[b-1].push_back({a-1, c, i});
    }

    // ダイクストラ法
    vector<bool> ans(M, true);
    for (int n = 0; n < N; n++) {
        vector<int> d(N, INF);
        priority_queue<tiii, vector<tiii>, greater<tiii>> q;
        q.push({0, n, -1}); // (距離の合計, 頂点の番号, 辺の番号)
        while (!q.empty()) {
            auto [C, v, i] = q.top();
            q.pop();
            if (d[v] < C) continue;

            if (i != -1) ans[i] = false;

            for (auto [u, c, i] : g[v]) {
                int C_new = C + c;
                if (d[u] > C_new) {
                    q.push({C_new, u, i});
                    d[u] = C_new;
                }
            }
        }
    }

    int s = 0;
    for (int i = 0; i < M; i++) {
        s += ans[i];
    }
    cout << s << endl;
}
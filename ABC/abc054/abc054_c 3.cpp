#include <bits/stdc++.h>
using namespace std;

int main() {
    int N, M, a, b;
    cin >> N >> M;

    vector<vector<int>> g(N);
    for (int i = 0; i < M; i++) {
        cin >> a >> b;
        g[a-1].push_back(b-1);
        g[b-1].push_back(a-1);
    }

    vector<vector<int>> dp(1 << N, vector<int>(N, 0));
    // dp[b][i] := 頂点1から出発し、ビット列bで表される集合に含まれる全ての頂点を巡って頂点iに到着するまでの場合の和
    dp[1][0] = 1;

    // 集合のサイズを1つずつ大きくしていく
    for (int b = 1; b < (1 << N); b++) {
        for (int i = 0; i < N; i++) {
            if (((b >> i) & 1) == 0) continue;

            for (int j : g[i]) {
                if (((b >> j) & 1) == 1) continue;

                dp[b | (1 << j)][j] += dp[b][i];
            }
        }
    }

    int ans = 0;
    for (int i = 0; i < N; i++ ) {
        ans += dp[(1 << N) - 1][i];
    }
    cout << ans << endl;
}
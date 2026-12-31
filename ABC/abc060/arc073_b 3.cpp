#include <bits/stdc++.h>
using namespace std;

int main() {
    long long N, W, w, v;
    cin >> N >> W;

    vector<unordered_map<long long, long long>> dp(N+1); // dp[i][w] := i個目の物までで、選んだ物の重さの和がw(≤W)の時の価値の総和の最大値
    dp[0][0] = 0;
    for (long long i = 0; i < N; i++) {
        cin >> w >> v;
        for (auto [j, M] : dp[i]) {
            dp[i+1][j] = max(dp[i+1][j], M);
            if (j + w <= W) {
                dp[i+1][j+w] = max(dp[i+1][j+w], M + v);
            }
        }
    }

    long long ans = 0;
    for (auto [j, M] : dp[N]) {
        ans = max(ans, M);
    }
    cout << ans << endl;
}
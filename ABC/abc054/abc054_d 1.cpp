#include <bits/stdc++.h>
using namespace std;

int main() {
    int N, M_a, M_b, a, b, c, INF = 1 << 30;
    cin >> N >> M_a >> M_b;

    vector<vector<int>> dp(401, vector<int>(401, INF));
    dp[0][0] = 0;
    for (int i = 0; i < N; i++) {
        cin >> a >> b >> c;
        for (int j = 400 - a; j >= 0; j--) {
            for (int k = 400 - b; k >= 0; k--) {
                dp[j+a][k+b] = min(dp[j+a][k+b], dp[j][k] + c);
            }
        }
    }

    int ans = INF;
    int i = 1;
    while (M_a * i <= 400 && M_b * i <= 400) {
        ans = min(ans, dp[M_a * i][M_b * i]);
        i++;
    }

    cout << (ans != INF ? ans : -1) << endl;
}
#include <bits/stdc++.h>
using namespace std;

int main() {
    // 300点解法
    long long N, ans = - 1LL << 62;
    cin >> N;
    vector<long long> a(3*N);
    for (long long i = 0; i < 3*N; i++) cin >> a[i];

    vector<vector<long long>> dp1(3*N + 1, vector<long long>(N+1, - 1LL << 61));
    // dp1[i][j] := a_1〜a_iからj個の要素を選んだ総和の最大値
    dp1[0][0] = 0;
    for (long long i = 0; i < 3*N; i++) {
        dp1[i+1][0] = 0;
        for (long long j = N; j > 0; j--) {
            dp1[i+1][j] = max({dp1[i+1][j], dp1[i][j], dp1[i][j-1] + a[i]});
        }
    }

    vector<vector<long long>> dp2(3*N + 1, vector<long long>(N+1, 1LL << 61));
    // dp2[i][j] := a_{i+1}〜a_{3*N}からj個の要素を選んだ総和の最小値
    dp2[3*N][0] = 0;
    for (long long i = 3*N; i > 0; i--) {
        dp2[i-1][0] = 0;
        for (long long j = N; j > 0; j--) {
            dp2[i-1][j] = min({dp2[i-1][j], dp2[i][j], dp2[i][j-1] + a[i-1]});
        }
    }

    for (long long i = N; i <= 2*N; i++) {
        ans = max(ans, dp1[i][N] - dp2[i][N]);
    }

    cout << ans << endl;
}
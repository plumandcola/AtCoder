#include <bits/stdc++.h>
using namespace std;

int main() {
    long long N, W;
    cin >> N >> W;

    vector<long long> w(N), v(N);
    vector<vector<long long>> items(4); // items[i] := w - w_1 = iの物の価値のlist
    for (long long i = 0; i < N; i++) {
        cin >> w[i] >> v[i];
        items[w[i] - w[0]].push_back(v[i]);
    }

    vector<vector<long long>> s(4, vector<long long>(1, 0)); // s[i] := items[i]の累積和
    for (long long i = 0; i < 4; i++) {
        sort(items[i].begin(), items[i].end(), greater<long long>());
        for (long long j = 0; j < items[i].size(); j++) {
            s[i].push_back(s[i].back() + items[i][j]);
        }
    }

    long long ans = 0;
    for (long long i = 0; i <= items[0].size(); i++) { // w - w_1 = 0の物をi個入れる
        for (long long j = 0; j <= items[1].size(); j++) { // w - w_1 = 1の物をj個入れる
            for (long long k = 0; k <= items[2].size(); k++) { // w - w_1 = 2の物をk個入れる
                if (w[0] * i + (w[0] + 1) * j + (w[0] + 2) * k > W) continue;

                long long l = min((long long)items[3].size(), (W - w[0] * i - (w[0] + 1) * j - (w[0] + 2) * k) / (w[0] + 3)); // w - w_1 = 3の物をl個入れる
                ans = max(ans, s[0][i] + s[1][j] + s[2][k] + s[3][l]);
            }
        }
    }

    cout << ans << endl;
}
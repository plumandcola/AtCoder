#include <bits/stdc++.h>
using namespace std;

long long sum(vector<long long>& v, const long long& n) {
    long long s = 0;
    for (long long i = 0; i < n; i++) s += v[i];
    return s;
}

int main() {
    long long N, W;
    cin >> N >> W;

    vector<long long> w(N), v(N);
    vector<vector<long long>> items(4); // items[i] := w - w_1 = iの物の価値のlist
    for (long long i = 0; i < N; i++) {
        cin >> w[i] >> v[i];
        items[w[i] - w[0]].push_back(v[i]);
    }

    for (long long i = 0; i < 4; i++) {
        sort(items[i].begin(), items[i].end(), greater<long long>());
    }

    long long ans = 0;
    for (long long i = 0; i <= items[0].size(); i++) { // w - w_1 = 0の物をi個入れる
        for (long long j = 0; j <= items[1].size(); j++) { // w - w_1 = 1の物をj個入れる
            for (long long k = 0; k <= items[2].size(); k++) { // w - w_1 = 2の物をk個入れる
                for (long long l = 0; l <= items[3].size(); l++) { // w - w_1 = 3の物をl個入れる
                    if (w[0] * i + (w[0] + 1) * j + (w[0] + 2) * k + (w[0] + 3) * l > W) continue;

                    ans = max(ans, sum(items[0], i) + sum(items[1], j) + sum(items[2], k) + sum(items[3], l));
                }
            }
        }
    }

    cout << ans << endl;
}
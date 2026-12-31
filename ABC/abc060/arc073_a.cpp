#include <bits/stdc++.h>
using namespace std;

int main() {
    int N, T, t;
    cin >> N >> T;

    int ans = 0;
    int r = 0; // 前の人がシャワーを使ったあとにシャワーが止まる時間
    for (int i = 0; i < N; i++) {
        cin >> t;
        ans += t + T - max(t, r);
        r = t + T;
    }

    cout << ans << endl;
}
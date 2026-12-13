#include <bits/stdc++.h>
using namespace std;

int main() {
    int K, S;
    cin >> K >> S;

    int ans = 0;

    if (K + 1 <= S && S <= 2*K + 1) {
        ans += (3*K - S + 1) * (S - K) / 2;
    } else if (S > 2*K + 1) {
        ans += (3*K - S + 1) * (3*K - S + 2) / 2;
    }

    if (S <= K - 1) {
        ans += (S + 1) * (S + 2) / 2;
    } else if (2*K >= S && S > K - 1) {
        ans += (S + 2) * (2*K - S + 1) / 2;
    }

    cout << ans << endl;
}
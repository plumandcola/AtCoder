#include <bits/stdc++.h>
using namespace std;

int main() {
    int K, S;
    cin >> K >> S;

    int ans = 0;
    for (int Z = 0; Z <= min(S-K-1, K); Z++) {
        ans += max(0, 2*K - S + Z + 1);
    }
    for (int Z = max(0, S-K); Z <= K; Z++) {
        ans += max(0, S - Z + 1);
    }

    cout << ans << endl;
}
#include <bits/stdc++.h>
using namespace std;

int main() {
    int K, S;
    cin >> K >> S;

    int ans = 0;
    for (int Z = 0; Z <= K; Z++) {
        ans += max(0, min(S - Z + 1, 2*K - S + Z + 1));
    }

    cout << ans << endl;
}
#include <bits/stdc++.h>
using namespace std;

int main() {
    long long N, A, B;
    cin >> N >> A >> B;
    vector<long long> X(N);
    for (long long i = 0; i < N; i++) cin >> X[i];

    long long ans = 0;
    for (int i = 0; i < N-1; i++) {
        ans += min((X[i+1] - X[i]) * A, B);
    }

    cout << ans << endl;
}
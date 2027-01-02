#include <bits/stdc++.h>
using namespace std;

int main() {
    long long N, K, a, b;
    cin >> N >> K;

    vector<long long> count(100001, 0);
    for (long long i = 0; i < N; i++) {
        cin >> a >> b;
        count[a] += b;
    }

    long long n = 0, s = 0; // s := nまでの整数の個数
    while (s < K) {
        n++;
        s += count[n];
    }

    cout << n << endl;
}
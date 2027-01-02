#include <bits/stdc++.h>
using namespace std;

int main() {
    long long N, K, a, b;
    cin >> N >> K;

    vector<pair<long long, long long>> nums;
    for (long long i = 0; i < N; i++) {
        cin >> a >> b;
        nums.push_back({a, b});
    }
    sort(nums.begin(), nums.end());

    long long s = 0; // これまでの整数の個数
    for (auto [a, b] : nums) {
        s += b;
        if (s >= K) {
            cout << a << endl;
            return 0;
        }
    }
}
#include <bits/stdc++.h>
using namespace std;

int main() {
    // 500点解法
    long long N, s1 = 0, s2 = 0, ans = - 1LL << 62; // s1, s2は、のちにaの和を格納する
    cin >> N;
    vector<long long> a(3*N);
    for (long long i = 0; i < 3*N; i++) cin >> a[i];

    vector<long long> dp1(N+1, - 1LL << 61);
    // dp1[i] := a_1〜a_{i + N}からN個の要素を選んだ総和の最大値
    priority_queue<long long, vector<long long>, greater<long long>> q1;
    for (long long i = 0; i < N; i++) {
        q1.push(a[i]);
        s1 += a[i];
    }
    dp1[0] = s1;
    for (long long i = 0; i < N; i++) {
        s1 += a[i+N];
        q1.push(a[i+N]);
        // 最小値を取り出して和から引く
        s1 -= q1.top();
        q1.pop();
        dp1[i+1] = s1;
    }

    vector<long long> dp2(N+1, 1LL << 61);
    // dp2[i] := a_{i + N}〜a_{3*N}からN個の要素を選んだ総和の最小値
    priority_queue<long long> q2;
    for (long long i = 2*N; i < 3*N; i++) {
        q2.push(a[i]);
        s2 += a[i];
    }
    dp2[N] = s2;
    for (long long i = 0; i < N; i++) {
        s2 += a[2*N - i - 1];
        q2.push(a[2*N - i - 1]);
        // 最大値を取り出して和から引く
        s2 -= q2.top();
        q2.pop();
        dp2[N-i-1] = s2;
    }

    for (long long i = 0; i <= N; i++) {
        ans = max(ans, dp1[i] - dp2[i]);
    }
    cout << ans << endl;
}
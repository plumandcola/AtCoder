#include <bits/stdc++.h>
using namespace std;

int main() {
    long long a, b, x;
    cin >> a >> b >> x;

    if (a == 0) cout << b / x + 1 << endl; // -1を割るとC++では挙動が異なるので、例外処理
    else cout << b / x - (a-1) / x << endl;
}
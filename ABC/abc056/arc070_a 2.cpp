#include <bits/stdc++.h>
using namespace std;

int main() {
    long long X;
    cin >> X;

    // 二分探索
    long long l = 0;
    long long r = 50000;
    while (r - l > 1) {
        long long mid = (l + r) / 2;
        if (mid * (mid + 1) / 2 >= X) r = mid;
        else l = mid;
    }

    cout << r << endl;
}
#include <bits/stdc++.h>
using namespace std;

int main() {
    int W, a, b;
    cin >> W >> a >> b;

    cout << max({b - a - W, 0, a - b - W}) << endl;
}
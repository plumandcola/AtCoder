#include <bits/stdc++.h>
using namespace std;

int main() {
    int W, H, N, x, y, a;
    cin >> W >> H >> N;

    int l = 0; // 左
    int r = W; // 右
    int d = 0; // 下
    int u = H; // 上

    for (int i = 0; i < N; i++) {
        cin >> x >> y >> a;
        if (a == 1) l = max(l, x);
        else if (a == 2) r = min(r, x);
        else if (a == 3) d = max(d, y);
        else if (a == 4) u = min(u, y);
    }

    cout << max(0, r - l) * max(0, u - d) << endl;
}
#include <bits/stdc++.h>
using namespace std;

int main() {
    int W, H, N, x, y, a;
    cin >> W >> H >> N;
    vector<vector<bool>> ans(H, vector<bool>(W, true));

    for (int i = 0; i < N; i++) {
        cin >> x >> y >> a;
        if (a == 1) {
            for (int i = 0; i < H; i++) {
                for (int j = 0; j < x; j++) ans[i][j] = false;
            }
        } else if (a == 2) {
            for (int i = 0; i < H; i++) {
                for (int j = x; j < W; j++) ans[i][j] = false;
            }
        } else if (a == 3) {
            for (int i = 0; i < y; i++) {
                for (int j = 0; j < W; j++) ans[i][j] = false;
            }
        } else if (a == 4) {
            for (int i = y; i < H; i++) {
                for (int j = 0; j < W; j++) ans[i][j] = false;
            }
        }
    }

    int s = 0;
    for (int i = 0; i < H; i++) {
        for (int j = 0; j < W; j++) s += ans[i][j];
    }

    cout << s << endl;
}
#include <bits/stdc++.h>
using namespace std;

long long diff(const vector<long long>& v) {
    // vの最大値 - vの最小値
    return *max_element(v.begin(), v.end()) - *min_element(v.begin(), v.end());
}

int main() {
    long long H, W, ans = 1LL << 62, h, w;
    cin >> H >> W;
    vector<long long> areas(3);

    h = H / 3;
    // T字の分け目で分ける場合
    areas = {h * W, (H - h) * (W / 2), (H - h) * (W - W / 2)};
    ans = min(ans, diff(areas));

    // 横向きの分け目2つで分ける場合
    areas = {h * W, (H - h) / 2 * W, (H - h - (H - h) / 2) * W};
    ans = min(ans, diff(areas));

    h = H / 3 + 1;
    // T字の分け目で分ける場合
    areas = {h * W, (H - h) * (W / 2), (H - h) * (W - W / 2)};
    ans = min(ans, diff(areas));

    // 横向きの分け目2つで分ける場合
    areas = {h * W, (H - h) / 2 * W, (H - h - (H - h) / 2) * W};
    ans = min(ans, diff(areas));

    w = W / 3;
    // T字の分け目で分ける場合
    areas = {H * w, (H / 2) * (W - w), (H - H / 2) * (W - w)};
    ans = min(ans, diff(areas));

    // 縦向きの分け目2つで分ける場合
    areas = {H * w, H * ((W - w) / 2), H * (W - w - (W - w) / 2)};
    ans = min(ans, diff(areas));

    w = W / 3 + 1;
    // T字の分け目で分ける場合
    areas = {H * w, (H / 2) * (W - w), (H - H / 2) * (W - w)};
    ans = min(ans, diff(areas));

    // 縦向きの分け目2つで分ける場合
    areas = {H * w, H * ((W - w) / 2), H * (W - w - (W - w) / 2)};
    ans = min(ans, diff(areas));

    cout << ans << endl;
}
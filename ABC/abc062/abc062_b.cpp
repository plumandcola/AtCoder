#include <bits/stdc++.h>
using namespace std;

int main() {
    int H, W;
    cin >> H >> W;
    string a;

    cout << string(W+2, '#') << endl;
    for (int i = 0; i < H; i++) {
        cout << '#';
        cin >> a;
        cout << a;
        cout << '#' << endl;
    }
    cout << string(W+2, '#') << endl;
}
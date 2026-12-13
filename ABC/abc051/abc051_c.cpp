#include <bits/stdc++.h>
using namespace std;

int main() {
    int sx, sy, tx, ty;
    cin >> sx >> sy >> tx >> ty;

    cout << 'L';
    cout << string(ty - sy + 1, 'U');
    cout << string(tx - sx + 1, 'R');
    cout << 'D';

    cout << string(tx - sx, 'L');
    cout << string(ty - sy, 'D');

    cout << string(tx - sx, 'R');
    cout << string(ty - sy, 'U');

    cout << 'R';
    cout << string(ty - sy + 1, 'D');
    cout << string(tx - sx + 1, 'L');
    cout << 'U';
}
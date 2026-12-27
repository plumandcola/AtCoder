#include <bits/stdc++.h>
using namespace std;

int main() {
    long long X;
    cin >> X;

    long long s = 0;
    long long i = 1;
    while (true) {
        s += i;
        if (s >= X) {
            cout << i << endl;
            break;
        }
        i++;
    }
}
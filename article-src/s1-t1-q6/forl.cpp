#include <bits/stdc++.h>
using namespace std;

int main() {
    for (int i = 1; i <= 5; i++) cout << i << " ";
    cout << "\n";
    for (int i = 5; i >= 1; i--) cout << i << " ";
    cout << "\n";
    for (int i = 1; i <= 3; i++) {          // rows
        for (int j = 1; j <= i; j++) {      // stars in row i
            cout << "* ";
        }
        cout << "\n";
    }
    return 0;
}

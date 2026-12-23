#include <bits/stdc++.h>
using namespace std;

void pattern4(int n) {
    for (int i = 1; i <= n; i++) {                       // row i
        for (int j = 1; j <= i; j++) cout << i << " ";   // row number i, i baar
        cout << "\n";
    }
}

int main() {
    pattern4(5);
    return 0;
}

#include <bits/stdc++.h>
using namespace std;

void pattern6(int n) {
    for (int i = 0; i < n; i++) {                            // row i
        for (int j = 1; j <= n - i; j++) cout << j << " ";   // 1 se n-i tak
        cout << "\n";
    }
}

int main() {
    pattern6(5);
    return 0;
}

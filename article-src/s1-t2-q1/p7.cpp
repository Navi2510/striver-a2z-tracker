#include <bits/stdc++.h>
using namespace std;

void pattern7(int n) {
    for (int i = 0; i < n; i++) {                          // row i (pyramid)
        for (int j = 0; j < n - i - 1; j++) cout << " ";   // left spaces: n-i-1
        for (int j = 0; j < 2 * i + 1; j++) cout << "*";   // stars: 2i+1 (odd: 1, 3, 5...)
        for (int j = 0; j < n - i - 1; j++) cout << " ";   // right spaces (shape symmetric)
        cout << "\n";
    }
}

int main() {
    pattern7(5);
    return 0;
}

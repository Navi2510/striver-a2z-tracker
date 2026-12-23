#include <bits/stdc++.h>
using namespace std;

void pattern5(int n) {
    for (int i = 0; i < n; i++) {                       // row i
        for (int j = 0; j < n - i; j++) cout << "* ";   // stars n se ghatte: n - i
        cout << "\n";
    }
}

int main() {
    pattern5(5);
    return 0;
}

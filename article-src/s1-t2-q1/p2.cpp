#include <bits/stdc++.h>
using namespace std;

void pattern2(int n) {
    for (int i = 0; i < n; i++) {                    // row i
        for (int j = 0; j <= i; j++) cout << "* ";   // row i me i+1 stars
        cout << "\n";
    }
}

int main() {
    pattern2(5);
    return 0;
}

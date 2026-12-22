#include <bits/stdc++.h>
using namespace std;

void pattern21(int n) {
    for (int i = 0; i < n; i++) {   // har cell (i, j)
        for (int j = 0; j < n; j++) {
            if (i == 0 || j == 0 || i == n - 1 || j == n - 1) cout << "*";   // border → star, andar → space
            else cout << " ";
        }
        cout << "\n";
    }
}

int main() {
    pattern21(5);
    return 0;
}

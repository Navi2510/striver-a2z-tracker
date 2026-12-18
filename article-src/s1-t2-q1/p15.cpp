#include <bits/stdc++.h>
using namespace std;

void pattern15(int n) {
    for (int i = 0; i < n; i++) {
        for (char ch = 'A'; ch <= 'A' + (n - i - 1); ch++) cout << ch << " ";
        cout << "\n";
    }
}

int main() {
    pattern15(5);
    return 0;
}

#include <bits/stdc++.h>
using namespace std;

void pattern13(int n) {
    int num = 1;   // chalta counter, rows ke paar bhi badhta
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= i; j++) {   // row i me i numbers
            cout << num << " ";
            num++;   // agla number
        }

        cout << "\n";
    }
}

int main() {
    pattern13(5);
    return 0;
}

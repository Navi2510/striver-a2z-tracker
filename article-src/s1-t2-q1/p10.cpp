#include <bits/stdc++.h>
using namespace std;

void pattern10(int n) {
    for (int i = 1; i <= 2 * n - 1; i++) {               // total 2n-1 rows
        int stars = (i <= n) ? i : 2 * n - i;            // i <= n → i stars (badhte), warna 2n-i (ghatte)
        for (int j = 1; j <= stars; j++) cout << "* ";   // utne stars
        cout << "\n";
    }
}

int main() {
    pattern10(5);
    return 0;
}

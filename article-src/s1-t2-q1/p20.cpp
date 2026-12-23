#include <bits/stdc++.h>
using namespace std;

void pattern20(int n) {
    int spaces = 2 * n - 2;   // beech ke spaces shuru me 2n-2
    for (int i = 1; i <= 2 * n - 1; i++) {
        int stars = (i > n) ? 2 * n - i : i;   // upper half badhte, lower ghatte
        for (int j = 1; j <= stars; j++) cout << "*";
        for (int j = 1; j <= spaces; j++) cout << " ";   // beech ke spaces
        for (int j = 1; j <= stars; j++) cout << "*";
        cout << "\n";
        if (i < n)
            spaces -= 2;   // upar: spaces kam
        else
            spaces += 2;   // neeche: spaces zyada
    }
}

int main() {
    pattern20(5);
    return 0;
}

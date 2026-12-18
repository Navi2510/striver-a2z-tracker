#include <bits/stdc++.h>
using namespace std;

int main() {
    int n = 7789, cnt = 0;
    while (n > 0) {
        cnt++;
        n = n / 10;        // drop the last digit
    }
    cout << "digits = " << cnt << "\n";

    int x = 100;
    do {
        cout << "do-while ran once\n";
    } while (x < 10);      // false, but the body already ran
    return 0;
}

#include <bits/stdc++.h>
using namespace std;

void f(int i, int n) {
    if (i > n) return;                // base case
    cout << "Hi\n";
    f(i + 1, n);                      // smaller problem: one print fewer
}

int main() {
    f(1, 3);
    return 0;
}

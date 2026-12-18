#include <bits/stdc++.h>
using namespace std;

int main() {
    vector<int> a = {5, 2, 8, 1};
    sort(a.begin(), a.end());
    cout << "[" << a[0] << ", " << a[1] << ", " << a[2] << ", " << a[3] << "]\n";
    vector<int> b = {5, 2, 8, 1};
    sort(b.begin(), b.end(), greater<int>());              // descending
    cout << "[" << b[0] << ", " << b[1] << ", " << b[2] << ", " << b[3] << "]\n";
    cout << "index of 5 = " << (lower_bound(a.begin(), a.end(), 5) - a.begin()) << "\n";
    cout << "max = " << *max_element(a.begin(), a.end()) << "\n";
    return 0;
}

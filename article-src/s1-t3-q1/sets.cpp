#include <bits/stdc++.h>
using namespace std;

int main() {
    set<int> ts = {5, 1, 3, 1};                // sorted, unique
    cout << "[";
    for (auto it = ts.begin(); it != ts.end(); ++it) cout << (it == ts.begin() ? "" : ", ") << *it;
    cout << "] contains 3? " << (ts.count(3) ? "true" : "false") << "\n";
    cout << "ceiling(2)=" << *ts.lower_bound(2) << " first=" << *ts.begin() << "\n";
    unordered_set<int> hs = {5, 1, 3, 1};      // unique, no order
    cout << "hash size=" << hs.size() << "\n";
    return 0;
}

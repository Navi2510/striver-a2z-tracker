#include <bits/stdc++.h>
using namespace std;

int main() {
    // Step 1: min-heap (C++ me greater<int> dena padta)
    priority_queue<int, vector<int>, greater<int>> minPq;
    for (int x : {5, 1, 8, 3, 2}) minPq.push(x);   // har push O(log n)
    cout << "min top: " << minPq.top() << "\n";    // top O(1)

    // Step 2: pop karte jao → sorted order me nikalta
    string s;
    while (!minPq.empty()) {
        s += to_string(minPq.top()) + " ";
        minPq.pop();
    }
    s.pop_back();
    cout << "min order: " << s << "\n";

    // Step 3: max-heap → C++ ka default
    priority_queue<int> maxPq;
    for (int x : {5, 1, 8, 3, 2}) maxPq.push(x);
    cout << "max top: " << maxPq.top() << "\n";

    // Step 4: array index rules (0-based)
    int i = 1;
    cout << "parent of 1: " << (i - 1) / 2 << ", children of 1: " << 2 * i + 1 << " " << 2 * i + 2 << "\n";
}

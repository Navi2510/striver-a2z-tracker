#include <bits/stdc++.h>
using namespace std;

int main() {
    vector<int> arr = {1000000000, -5, 7, 1000000000};
    unordered_map<int, int> freq;   // bade/negative numbers → array nahi, map

    for (int x : arr) freq[x]++;   // Step 1: precompute counts
    vector<int> queries = {1000000000, 3, -5};
    for (size_t i = 0; i < queries.size(); i++) {
        int q = queries[i];

        // Step 2: query: nahi hai to 0
        cout << (freq.count(q) ? freq[q] : 0) << (i + 1 < queries.size() ? " " : "\n");
    }

    return 0;
}

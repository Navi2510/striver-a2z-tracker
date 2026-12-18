#include <bits/stdc++.h>
using namespace std;

int main() {
    vector<int> arr = {1, 3, 2, 1, 3};
    vector<int> hash(13, 0);           // values are at most 12
    for (int x : arr) hash[x]++;       // pre-compute
    vector<int> queries = {1, 4, 2, 3, 12};
    for (size_t i = 0; i < queries.size(); i++) {
        cout << hash[queries[i]] << (i + 1 < queries.size() ? " " : "\n");   // fetch in O(1)
    }
    return 0;
}

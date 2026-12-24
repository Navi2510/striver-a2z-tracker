#include <bits/stdc++.h>
using namespace std;

int main() {
    // Step 1: 4 nodes, edges (undirected)
    int V = 4;
    vector<pair<int, int>> edges = {{0, 1}, {0, 2}, {1, 2}, {2, 3}};

    // Step 2: degree = kitne edges node se jude
    vector<int> deg(V, 0);
    for (auto [u, v] : edges) {
        deg[u]++;
        deg[v]++;
    }

    // Step 3: total degree = 2 × edges (har edge do nodes ko chhoota)
    int sum = 0;
    for (int i = 0; i < V; i++) {
        cout << "degree of " << i << ": " << deg[i] << "\n";
        sum += deg[i];
    }
    cout << "sum of degrees: " << sum << " = 2 x " << edges.size() << "\n";
}

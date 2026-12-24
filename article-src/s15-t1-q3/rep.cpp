#include <bits/stdc++.h>
using namespace std;

int main() {
    int V = 4;
    vector<pair<int, int>> edges = {{0, 1}, {0, 2}, {1, 2}, {2, 3}};

    // Step 1: adjacency matrix → mat[u][v] = 1 agar edge hai (V × V space)
    vector<vector<int>> mat(V, vector<int>(V, 0));
    for (auto [u, v] : edges) {
        mat[u][v] = 1;
        mat[v][u] = 1;
    }
    cout << "matrix:\n";
    for (auto& row : mat) {
        cout << "[";
        for (int j = 0; j < V; j++) cout << (j ? ", " : "") << row[j];
        cout << "]\n";
    }

    // Step 2: adjacency list → har node ke neighbours ki list (V + 2E space)
    vector<vector<int>> adj(V);
    for (auto [u, v] : edges) {
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    cout << "list:\n";
    for (int i = 0; i < V; i++) {
        cout << i << " -> [";
        for (size_t j = 0; j < adj[i].size(); j++) cout << (j ? ", " : "") << adj[i][j];
        cout << "]\n";
    }
}

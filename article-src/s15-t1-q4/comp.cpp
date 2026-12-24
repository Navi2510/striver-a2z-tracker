#include <bits/stdc++.h>
using namespace std;

void dfs(int u, vector<vector<int>>& adj, vector<bool>& vis) {
    vis[u] = true;
    for (int v : adj[u])
        if (!vis[v]) dfs(v, adj, vis);
}

int main() {
    // Step 1: 7 nodes, alag tukde
    int V = 7;
    vector<pair<int, int>> edges = {{0, 1}, {1, 2}, {3, 4}, {5, 6}};
    vector<vector<int>> adj(V);
    for (auto [u, v] : edges) {
        adj[u].push_back(v);
        adj[v].push_back(u);
    }

    // Step 2: har unvisited node se naya traversal = naya component
    vector<bool> vis(V, false);
    int components = 0;
    for (int i = 0; i < V; i++) {
        if (!vis[i]) {
            components++;
            dfs(i, adj, vis);
        }
    }
    cout << "components: " << components << "\n";
}

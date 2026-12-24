class Solution {
public:
    int makeConnected(int n, vector<vector<int>>& connections) {
        // Step 1: n nodes jodne ko kam se kam n − 1 cables chahiye
        if ((int)connections.size() < n - 1) return -1;
        int V = n;
        auto& edges = connections;
        vector<vector<int>> adj(V);
        for (auto& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);   // undirected → dono taraf
        }

        // Step 2: components gino (DFS); har extra component ko ek cable
        vector<bool> vis(V, false);
        int comps = 0;
        for (int i = 0; i < V; i++) {
            if (!vis[i]) {
                comps++;
                dfs(i, adj, vis);
            }
        }
        return comps - 1;
    }

    void dfs(int u, vector<vector<int>>& adj, vector<bool>& vis) {
        vis[u] = true;
        for (int v : adj[u])
            if (!vis[v]) dfs(v, adj, vis);
    }
};

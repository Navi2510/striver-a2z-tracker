class Solution {
public:
    bool isCycle(int V, vector<vector<int>>& edges) {
        vector<vector<int>> adj(V);
        for (auto& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);   // undirected → dono taraf
        }
        vector<bool> vis(V, false);

        // Step 1: har component pe DFS
        for (int s = 0; s < V; s++) {
            if (!vis[s] && dfs(s, -1, adj, vis)) return true;
        }
        return false;
    }

    bool dfs(int u, int parent, vector<vector<int>>& adj, vector<bool>& vis) {
        vis[u] = true;
        for (int v : adj[u]) {
            if (!vis[v]) {
                // Step 2: naya node → andar jao; wahan cycle mili to upar batao
                if (dfs(v, u, adj, vis)) return true;
            } else if (v != parent) {
                // Step 3: visited aur parent nahi → cycle
                return true;
            }
        }
        return false;
    }
};

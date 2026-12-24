class Solution {
public:
    int timer = 0;

    vector<vector<int>> criticalConnections(int n, vector<vector<int>>& connections) {
        vector<vector<int>> adj(n);
        for (auto& c : connections) {
            adj[c[0]].push_back(c[1]);
            adj[c[1]].push_back(c[0]);
        }

        // Step 1: tin = DFS me pahunchne ka time, low = subtree se (parent edge chhod ke) sabse chhota tin
        vector<int> tin(n), low(n);
        vector<bool> vis(n, false);
        vector<vector<int>> res;
        for (int i = 0; i < n; i++)
            if (!vis[i]) dfs(i, -1, adj, vis, tin, low, res);
        return res;
    }

    void dfs(int u, int parent, vector<vector<int>>& adj, vector<bool>& vis, vector<int>& tin, vector<int>& low, vector<vector<int>>& res) {
        vis[u] = true;
        tin[u] = low[u] = ++timer;
        for (int v : adj[u]) {
            if (v == parent) continue;
            if (!vis[v]) {
                dfs(v, u, adj, vis, tin, low, res);
                low[u] = min(low[u], low[v]);

                // Step 2: v ka subtree u ya usse upar nahi pahunch sakta → u–v bridge
                if (low[v] > tin[u]) res.push_back({u, v});
            } else {
                // Step 3: back edge → u upar wale node tak pahunch sakta
                low[u] = min(low[u], tin[v]);
            }
        }
    }
};

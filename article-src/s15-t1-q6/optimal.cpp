class Solution {
public:
    vector<int> dfsOfGraph(int V, vector<vector<int>>& edges) {
        vector<vector<int>> adj(V);
        for (auto& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);   // undirected → dono taraf
        }
        vector<int> res;
        vector<bool> vis(V, false);
        dfs(0, adj, vis, res);
        return res;
    }

    void dfs(int u, vector<vector<int>>& adj, vector<bool>& vis, vector<int>& res) {
        // Step 1: node visit karo
        vis[u] = true;
        res.push_back(u);

        // Step 2: pehla unvisited neighbour → poora gehraai tak, phir agla
        for (int v : adj[u]) {
            if (!vis[v]) dfs(v, adj, vis, res);
        }
    }
};

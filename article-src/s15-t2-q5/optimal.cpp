class Solution {
public:
    bool isCycle(int V, vector<vector<int>>& edges) {
        vector<vector<int>> adj(V);
        for (auto& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);   // undirected → dono taraf
        }
        vector<bool> vis(V, false);

        // Step 1: har component pe BFS (graph tukdon me ho sakta)
        for (int s = 0; s < V; s++) {
            if (vis[s]) continue;
            queue<pair<int, int>> q;   // {node, parent}
            q.push({s, -1});
            vis[s] = true;
            while (!q.empty()) {
                auto [u, parent] = q.front();
                q.pop();
                for (int v : adj[u]) {
                    if (!vis[v]) {
                        // Step 2: naya node → aage
                        vis[v] = true;
                        q.push({v, u});
                    } else if (v != parent) {
                        // Step 3: visited aur parent nahi → dusre raaste se pahunch chuke → cycle
                        return true;
                    }
                }
            }
        }
        return false;
    }
};

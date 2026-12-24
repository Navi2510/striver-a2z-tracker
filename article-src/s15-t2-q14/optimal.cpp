class Solution {
public:
    bool isCyclic(int V, vector<vector<int>>& edges) {
        vector<vector<int>> adj(V);
        for (auto& e : edges) adj[e[0]].push_back(e[1]);   // directed u → v
        vector<bool> vis(V, false), onPath(V, false);

        // Step 1: har unvisited node se DFS
        for (int s = 0; s < V; s++) {
            if (!vis[s] && dfs(s, adj, vis, onPath)) return true;
        }
        return false;
    }

    bool dfs(int u, vector<vector<int>>& adj, vector<bool>& vis, vector<bool>& onPath) {
        // Step 2: visited + abhi ke raaste (path) pe
        vis[u] = true;
        onPath[u] = true;

        for (int v : adj[u]) {
            if (!vis[v]) {
                if (dfs(v, adj, vis, onPath)) return true;
            } else if (onPath[v]) {
                return true;   // Step 3: abhi ke raaste ka node dobara → cycle
            }
        }

        // Step 4: wapas jaate raaste se hatao
        onPath[u] = false;
        return false;
    }
};

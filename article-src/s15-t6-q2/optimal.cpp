class Solution {
public:
    int timer = 0;

    vector<int> articulationPoints(int V, vector<vector<int>>& edges) {
        vector<vector<int>> adj(V);
        for (auto& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);   // undirected → dono taraf
        }
        vector<int> tin(V), low(V);
        vector<bool> vis(V, false), mark(V, false);
        for (int i = 0; i < V; i++)
            if (!vis[i]) dfs(i, -1, adj, vis, tin, low, mark);

        // Step 4: marked nodes sorted; koi nahi → [-1]
        vector<int> res;
        for (int i = 0; i < V; i++)
            if (mark[i]) res.push_back(i);
        if (res.empty()) res.push_back(-1);
        return res;
    }

    void dfs(int u, int parent, vector<vector<int>>& adj, vector<bool>& vis, vector<int>& tin, vector<int>& low, vector<bool>& mark) {
        vis[u] = true;
        tin[u] = low[u] = ++timer;
        int children = 0;
        for (int v : adj[u]) {
            if (v == parent) continue;
            if (!vis[v]) {
                dfs(v, u, adj, vis, tin, low, mark);
                low[u] = min(low[u], low[v]);

                // Step 1: v ka subtree u se upar nahi ja sakta → u hatao to wo kat jaata (root nahi ho to)
                if (low[v] >= tin[u] && parent != -1) mark[u] = true;
                children++;
            } else {
                // Step 2: back edge → tin se low update
                low[u] = min(low[u], tin[v]);
            }
        }

        // Step 3: root tabhi AP jab DFS tree me 2+ bachche
        if (parent == -1 && children > 1) mark[u] = true;
    }
};

class Solution {
public:
    vector<int> topoSort(int V, vector<vector<int>>& edges) {
        vector<vector<int>> adj(V);
        for (auto& e : edges) adj[e[0]].push_back(e[1]);   // directed u → v
        vector<bool> vis(V, false);
        stack<int> st;

        // Step 1: har unvisited node se DFS
        for (int i = 0; i < V; i++)
            if (!vis[i]) dfs(i, adj, vis, st);

        // Step 3: stack ka top se neeche = topo order
        vector<int> res;
        while (!st.empty()) {
            res.push_back(st.top());
            st.pop();
        }
        return res;
    }

    void dfs(int u, vector<vector<int>>& adj, vector<bool>& vis, stack<int>& st) {
        vis[u] = true;
        for (int v : adj[u])
            if (!vis[v]) dfs(v, adj, vis, st);

        // Step 2: saare aage wale ho gaye → ab u ko stack pe (u unse pehle aayega)
        st.push(u);
    }
};

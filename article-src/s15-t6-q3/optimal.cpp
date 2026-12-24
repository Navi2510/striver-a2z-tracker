class Solution {
public:
    int kosaraju(int V, vector<vector<int>>& edges) {
        vector<vector<int>> adj(V);
        for (auto& e : edges) adj[e[0]].push_back(e[1]);   // directed u → v

        // Step 1: DFS, finish hone ke order me stack (jo sabse der me khatam wo upar)
        vector<bool> vis(V, false);
        stack<int> st;
        for (int i = 0; i < V; i++)
            if (!vis[i]) dfs1(i, adj, vis, st);

        // Step 2: saare arrows ulte
        vector<vector<int>> rev(V);
        for (auto& e : edges) rev[e[1]].push_back(e[0]);

        // Step 3: stack ke order me ulte graph pe DFS; har naya DFS = ek SCC
        fill(vis.begin(), vis.end(), false);
        int cnt = 0;
        while (!st.empty()) {
            int u = st.top();
            st.pop();
            if (!vis[u]) {
                cnt++;
                dfs2(u, rev, vis);
            }
        }
        return cnt;
    }

    void dfs1(int u, vector<vector<int>>& adj, vector<bool>& vis, stack<int>& st) {
        vis[u] = true;
        for (int v : adj[u])
            if (!vis[v]) dfs1(v, adj, vis, st);
        st.push(u);
    }

    void dfs2(int u, vector<vector<int>>& rev, vector<bool>& vis) {
        vis[u] = true;
        for (int v : rev[u])
            if (!vis[v]) dfs2(v, rev, vis);
    }
};

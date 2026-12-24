class Solution {
public:
    vector<int> shortestPath(int N, int M, vector<vector<int>>& edges) {
        int V = N;
        vector<vector<pair<int, int>>> adj(V);
        for (auto& e : edges) adj[e[0]].push_back({e[1], e[2]});   // directed, weight

        // Step 1: topo order (DFS + stack)
        vector<bool> vis(V, false);
        stack<int> st;
        for (int i = 0; i < V; i++)
            if (!vis[i]) topo(i, adj, vis, st);

        // Step 2: topo order me relax → node tak aane wale saare edges pehle hi process
        const int INF = INT_MAX;
        vector<int> dist(V, INF);
        dist[0] = 0;
        while (!st.empty()) {
            int u = st.top();
            st.pop();
            if (dist[u] == INF) continue;   // source se pahunch hi nahi
            for (auto [v, w] : adj[u])
                if (dist[u] + w < dist[v]) dist[v] = dist[u] + w;
        }

        // Step 3: unreachable → −1
        for (int i = 0; i < V; i++)
            if (dist[i] == INF) dist[i] = -1;
        return dist;
    }

    void topo(int u, vector<vector<pair<int, int>>>& adj, vector<bool>& vis, stack<int>& st) {
        vis[u] = true;
        for (auto [v, w] : adj[u])
            if (!vis[v]) topo(v, adj, vis, st);
        st.push(u);
    }
};

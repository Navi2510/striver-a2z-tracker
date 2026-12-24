class Solution {
public:
    vector<int> dijkstra(int V, vector<vector<int>>& edges, int S) {
        vector<vector<pair<int, int>>> adj(V);
        for (auto& e : edges) {
            adj[e[0]].push_back({e[1], e[2]});
            adj[e[1]].push_back({e[0], e[2]});   // undirected
        }
        vector<int> dist(V, INT_MAX);
        dist[S] = 0;
        vector<bool> done(V, false);

        for (int k = 0; k < V; k++) {
            // Step 1: jo node final nahi, unme sabse chhoti dist wala (O(V) scan)
            int u = -1;
            for (int i = 0; i < V; i++)
                if (!done[i] && dist[i] != INT_MAX && (u == -1 || dist[i] < dist[u])) u = i;
            if (u == -1) break;
            done[u] = true;   // ab iski dist pakki

            // Step 2: padosiyon ko relax
            for (auto [v, w] : adj[u])
                if (dist[u] + w < dist[v]) dist[v] = dist[u] + w;
        }
        for (int& d : dist)
            if (d == INT_MAX) d = -1;
        return dist;
    }
};

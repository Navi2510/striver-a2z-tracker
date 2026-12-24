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

        // Step 1: min-heap of {dist, node}
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> pq;
        pq.push({0, S});

        while (!pq.empty()) {
            auto [d, u] = pq.top();
            pq.pop();

            // Step 2: purani (badi) entry → skip
            if (d > dist[u]) continue;

            // Step 3: relax; chhota mila to heap me daalo
            for (auto [v, w] : adj[u]) {
                if (d + w < dist[v]) {
                    dist[v] = d + w;
                    pq.push({dist[v], v});
                }
            }
        }
        for (int& x : dist)
            if (x == INT_MAX) x = -1;
        return dist;
    }
};

class Solution {
public:
    int findTheCity(int n, vector<vector<int>>& edges, int distanceThreshold) {
        int V = n;
        vector<vector<pair<int, int>>> adj(V);
        for (auto& e : edges) {
            adj[e[0]].push_back({e[1], e[2]});
            adj[e[1]].push_back({e[0], e[2]});   // undirected
        }
        int best = -1, bestCount = INT_MAX;

        // Step 1: har city se Dijkstra
        for (int s = 0; s < n; s++) {
            vector<int> dist(n, INT_MAX);
            dist[s] = 0;
            priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> pq;
            pq.push({0, s});
            while (!pq.empty()) {
                auto [d, u] = pq.top();
                pq.pop();
                if (d > dist[u]) continue;
                for (auto [v, w] : adj[u])
                    if (d + w < dist[v]) {
                        dist[v] = d + w;
                        pq.push({dist[v], v});
                    }
            }

            // Step 2: threshold ke andar kitne; kam (ya barabar aur bada index) → answer
            int cnt = 0;
            for (int j = 0; j < n; j++)
                if (j != s && dist[j] <= distanceThreshold) cnt++;
            if (cnt <= bestCount) {
                bestCount = cnt;
                best = s;
            }
        }
        return best;
    }
};

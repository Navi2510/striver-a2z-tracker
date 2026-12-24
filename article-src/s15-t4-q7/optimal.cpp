class Solution {
public:
    int findCheapestPrice(int n, vector<vector<int>>& flights, int src, int dst, int k) {
        vector<vector<pair<int, int>>> adj(n);
        for (auto& f : flights) adj[f[0]].push_back({f[1], f[2]});

        // Step 1: queue me {stops, node, cost}; stops har level pe +1 → stops ke order me (heap nahi chahiye)
        vector<int> cost(n, INT_MAX);
        cost[src] = 0;
        queue<array<int, 3>> q;
        q.push({0, src, 0});

        while (!q.empty()) {
            auto [stops, u, c] = q.front();
            q.pop();

            if (stops > k) continue;   // Step 2: k se zyada beech ke stops nahi

            // Step 3: sasta mila to update (stops ke saath)
            for (auto [v, w] : adj[u]) {
                if (c + w < cost[v]) {
                    cost[v] = c + w;
                    q.push({stops + 1, v, cost[v]});
                }
            }
        }
        return cost[dst] == INT_MAX ? -1 : cost[dst];
    }
};

class Solution {
public:
    int spanningTree(int V, vector<vector<int>>& edges) {
        vector<vector<pair<int, int>>> adj(V);
        for (auto& e : edges) {
            adj[e[0]].push_back({e[1], e[2]});
            adj[e[1]].push_back({e[0], e[2]});
        }

        // Step 1: min-heap of {weight, node}; node 0 se shuru (cost 0)
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> pq;
        pq.push({0, 0});
        vector<bool> inTree(V, false);
        int sum = 0;

        while (!pq.empty()) {
            auto [w, u] = pq.top();
            pq.pop();

            // Step 2: pehle se tree me → skip (warna cycle)
            if (inTree[u]) continue;
            inTree[u] = true;
            sum += w;

            // Step 3: u se bahar jaane wale saare edges heap me
            for (auto [v, wt] : adj[u])
                if (!inTree[v]) pq.push({wt, v});
        }
        return sum;
    }
};

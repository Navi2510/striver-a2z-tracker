class Solution {
public:
    vector<int> shortestPath(vector<vector<int>>& edges, int n, int src) {
        int V = n;
        vector<vector<int>> adj(V);
        for (auto& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);   // undirected → dono taraf
        }

        // Step 1: dist = ∞ (−1), src = 0
        vector<int> dist(V, -1);
        dist[src] = 0;

        // Step 2: BFS → har edge 1 ka, to pehli baar pahunchna = shortest
        queue<int> q;
        q.push(src);
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            for (int v : adj[u]) {
                if (dist[v] == -1) {
                    dist[v] = dist[u] + 1;
                    q.push(v);
                }
            }
        }
        return dist;
    }
};

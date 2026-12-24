class Solution {
public:
    vector<int> bfsOfGraph(int V, vector<vector<int>>& edges) {
        vector<vector<int>> adj(V);
        for (auto& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);   // undirected → dono taraf
        }

        // Step 1: 0 se shuru, visited mark karke queue me
        vector<int> res;
        vector<bool> vis(V, false);
        queue<int> q;
        q.push(0);
        vis[0] = true;

        while (!q.empty()) {
            // Step 2: front nikaalo, answer me
            int u = q.front();
            q.pop();
            res.push_back(u);

            // Step 3: unvisited neighbours → visited + queue (dobara na aayein)
            for (int v : adj[u]) {
                if (!vis[v]) {
                    vis[v] = true;
                    q.push(v);
                }
            }
        }
        return res;
    }
};

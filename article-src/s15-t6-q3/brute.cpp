class Solution {
public:
    int kosaraju(int V, vector<vector<int>>& edges) {
        vector<vector<int>> adj(V);
        for (auto& e : edges) adj[e[0]].push_back(e[1]);   // directed u → v

        // Step 1: har node se BFS → reach[i][j] = i se j pahunch sakte
        vector<vector<bool>> reach(V, vector<bool>(V, false));
        for (int s = 0; s < V; s++) {
            queue<int> q;
            q.push(s);
            reach[s][s] = true;
            while (!q.empty()) {
                int u = q.front();
                q.pop();
                for (int v : adj[u])
                    if (!reach[s][v]) {
                        reach[s][v] = true;
                        q.push(v);
                    }
            }
        }

        // Step 2: i aur j ek SCC me ⇔ dono ek dusre tak pahunchte; groups gino
        vector<bool> done(V, false);
        int cnt = 0;
        for (int i = 0; i < V; i++) {
            if (done[i]) continue;
            cnt++;
            for (int j = 0; j < V; j++)
                if (reach[i][j] && reach[j][i]) done[j] = true;
        }
        return cnt;
    }
};

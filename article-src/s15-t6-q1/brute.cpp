class Solution {
public:
    vector<vector<int>> criticalConnections(int n, vector<vector<int>>& connections) {
        vector<vector<int>> res;

        // Step 1: har edge ko hata ke dekho: kya u ab bhi v tak pahunchta?
        for (int skip = 0; skip < (int)connections.size(); skip++) {
            vector<vector<int>> adj(n);
            for (int i = 0; i < (int)connections.size(); i++) {
                if (i == skip) continue;
                adj[connections[i][0]].push_back(connections[i][1]);
                adj[connections[i][1]].push_back(connections[i][0]);
            }
            int u = connections[skip][0], v = connections[skip][1];

            // Step 2: nahi pahunchta → ye edge bridge
            vector<bool> vis(n, false);
            if (!reach(u, v, adj, vis)) res.push_back(connections[skip]);
        }
        return res;
    }

    bool reach(int u, int target, vector<vector<int>>& adj, vector<bool>& vis) {
        if (u == target) return true;
        vis[u] = true;
        for (int x : adj[u])
            if (!vis[x] && reach(x, target, adj, vis)) return true;
        return false;
    }
};

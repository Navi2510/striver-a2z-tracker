class Solution {
public:
    int findCircleNum(vector<vector<int>>& isConnected) {
        int n = isConnected.size(), count = 0;
        vector<bool> vis(n, false);

        // Step 1: har unvisited city se DFS → ek province
        for (int i = 0; i < n; i++) {
            if (!vis[i]) {
                count++;
                dfs(i, isConnected, vis);
            }
        }
        return count;
    }

    void dfs(int u, vector<vector<int>>& g, vector<bool>& vis) {
        // Step 2: city mark, phir uske saare jude cities
        vis[u] = true;
        for (int v = 0; v < (int)g.size(); v++) {
            if (g[u][v] == 1 && !vis[v]) dfs(v, g, vis);
        }
    }
};

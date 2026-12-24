class Solution {
public:
    bool isBipartite(vector<vector<int>>& graph) {
        vector<int> color(graph.size(), -1);

        // Step 1: har component DFS se rango
        for (int s = 0; s < (int)graph.size(); s++) {
            if (color[s] == -1 && !dfs(s, 0, graph, color)) return false;
        }
        return true;
    }

    bool dfs(int u, int c, vector<vector<int>>& g, vector<int>& color) {
        color[u] = c;
        for (int v : g[u]) {
            // Step 2: unrangi → ulta rang dekar andar
            if (color[v] == -1) {
                if (!dfs(v, 1 - c, g, color)) return false;
            } else if (color[v] == c) {
                return false;   // Step 3: same rang ka padosi → conflict
            }
        }
        return true;
    }
};

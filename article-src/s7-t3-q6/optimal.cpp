class Solution {
public:
    bool canColor(int node, int c, vector<vector<int>>& adj, vector<int>& color) {
        for (int nb : adj[node]) if (color[nb] == c) return false;   // a neighbour already has c
        return true;
    }
    bool solve(int node, int v, int m, vector<vector<int>>& adj, vector<int>& color) {
        if (node == v) return true;                            // every vertex got a colour
        for (int c = 1; c <= m; c++) {
            if (canColor(node, c, adj, color)) {
                color[node] = c;
                if (solve(node + 1, v, m, adj, color)) return true;
                color[node] = 0;                               // backtrack
            }
        }
        return false;
    }
    bool graphColoring(int v, vector<vector<int>>& edges, int m) {
        vector<vector<int>> adj(v);
        for (auto& e : edges) { adj[e[0]].push_back(e[1]); adj[e[1]].push_back(e[0]); }
        vector<int> color(v, 0);
        return solve(0, v, m, adj, color);
    }
};

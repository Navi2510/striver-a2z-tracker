class Solution {
public:
    bool canColor(int node, int c, vector<vector<int>>& adj, vector<int>& color) {
        for (int nb : adj[node])
            if (color[nb] == c) return false;   // kisi neighbour ke paas ye colour → nahi
        return true;
    }

    bool solve(int node, int v, int m, vector<vector<int>>& adj, vector<int>& color) {
        if (node == v) return true;   // base case: sab vertices rang gaye

        for (int c = 1; c <= m; c++) {   // Step 1: har colour try

            if (canColor(node, c, adj, color)) {   // Step 2: safe ho to rango
                color[node] = c;
                if (solve(node + 1, v, m, adj, color)) return true;   // agla vertex; chal gaya to true

                color[node] = 0;   // Step 3: backtrack
            }
        }

        return false;
    }

    bool graphColoring(int v, vector<vector<int>>& edges, int m) {
        vector<vector<int>> adj(v);
        for (auto& e : edges) {   // adjacency list (dono taraf)
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);
        }

        vector<int> color(v, 0);
        return solve(0, v, m, adj, color);
    }
};

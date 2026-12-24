class Solution {
public:
    int countDistinctIslands(vector<vector<int>>& grid) {
        int n = grid.size(), m = grid[0].size();
        vector<vector<bool>> vis(n, vector<bool>(m, false));
        set<vector<pair<int, int>>> shapes;

        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++)
                if (grid[i][j] == 1 && !vis[i][j]) {
                    // Step 1: island ke har cell ko start (i, j) se relative likho → shape
                    vector<pair<int, int>> shape;
                    dfs(grid, vis, i, j, i, j, shape);

                    // Step 2: same shape = same list → set me duplicates nahi
                    shapes.insert(shape);
                }
        return shapes.size();
    }

    void dfs(vector<vector<int>>& g, vector<vector<bool>>& vis, int r, int c, int r0, int c0, vector<pair<int, int>>& shape) {
        if (r < 0 || r >= (int)g.size() || c < 0 || c >= (int)g[0].size() || g[r][c] == 0 || vis[r][c]) return;
        vis[r][c] = true;
        shape.push_back({r - r0, c - c0});   // relative position
        dfs(g, vis, r - 1, c, r0, c0, shape);
        dfs(g, vis, r, c + 1, r0, c0, shape);
        dfs(g, vis, r + 1, c, r0, c0, shape);
        dfs(g, vis, r, c - 1, r0, c0, shape);
    }
};

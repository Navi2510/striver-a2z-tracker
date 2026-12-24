class Solution {
public:
    int numIslands(vector<vector<int>>& grid) {
        int n = grid.size(), m = grid[0].size(), count = 0;
        vector<vector<bool>> vis(n, vector<bool>(m, false));

        // Step 1: har unvisited land cell se DFS → ek island
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (grid[i][j] == 1 && !vis[i][j]) {
                    count++;
                    dfs(i, j, grid, vis);
                }
            }
        }
        return count;
    }

    void dfs(int r, int c, vector<vector<int>>& g, vector<vector<bool>>& vis) {
        // Step 2: bahar, paani ya visited → ruko
        if (r < 0 || r >= (int)g.size() || c < 0 || c >= (int)g[0].size() || g[r][c] == 0 || vis[r][c]) return;
        vis[r][c] = true;

        // Step 3: 8 directions me failo
        for (int dr = -1; dr <= 1; dr++)
            for (int dc = -1; dc <= 1; dc++) dfs(r + dr, c + dc, g, vis);
    }
};

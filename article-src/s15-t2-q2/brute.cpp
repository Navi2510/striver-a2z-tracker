class Solution {
public:
    int numIslands(vector<vector<int>>& grid) {
        int n = grid.size(), m = grid[0].size(), count = 0;
        vector<vector<bool>> vis(n, vector<bool>(m, false));

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (grid[i][j] == 1 && !vis[i][j]) {
                    // Step 1: naya land cell → naya island, BFS se poora island mark
                    count++;
                    queue<pair<int, int>> q;
                    q.push({i, j});
                    vis[i][j] = true;
                    while (!q.empty()) {
                        auto [r0, c0] = q.front();
                        q.pop();

                        // Step 2: 8 directions ke padosi
                        for (int dr = -1; dr <= 1; dr++) {
                            for (int dc = -1; dc <= 1; dc++) {
                                int r = r0 + dr, c = c0 + dc;
                                if (r >= 0 && r < n && c >= 0 && c < m && grid[r][c] == 1 && !vis[r][c]) {
                                    vis[r][c] = true;
                                    q.push({r, c});
                                }
                            }
                        }
                    }
                }
            }
        }
        return count;
    }
};

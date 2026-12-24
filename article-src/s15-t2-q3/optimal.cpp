class Solution {
public:
    int orangesRotting(vector<vector<int>>& grid) {
        int n = grid.size(), m = grid[0].size(), fresh = 0;
        vector<vector<int>> g = grid;

        // Step 1: saare sade oranges ek saath queue me (multi-source), fresh gino
        queue<pair<int, int>> q;
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++) {
                if (g[i][j] == 2) q.push({i, j});
                else if (g[i][j] == 1) fresh++;
            }

        int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
        int minutes = 0;
        while (!q.empty() && fresh > 0) {
            // Step 2: ek level = ek minute
            int size = q.size();
            for (int k = 0; k < size; k++) {
                auto [r0, c0] = q.front();
                q.pop();
                for (int d = 0; d < 4; d++) {
                    int r = r0 + dr[d], c = c0 + dc[d];
                    if (r >= 0 && r < n && c >= 0 && c < m && g[r][c] == 1) {
                        g[r][c] = 2;   // ab sada
                        fresh--;
                        q.push({r, c});
                    }
                }
            }
            minutes++;
        }

        // Step 3: fresh bache → kabhi nahi sadenge
        return fresh == 0 ? minutes : -1;
    }
};

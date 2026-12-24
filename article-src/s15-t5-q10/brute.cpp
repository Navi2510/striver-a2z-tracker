class Solution {
public:
    int largestIsland(vector<vector<int>>& grid) {
        int n = grid.size(), best = 0;
        bool anyZero = false;

        // Step 1: har 0 ko 1 karke dekho, island ka size BFS se, phir wapas 0
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                if (grid[i][j] == 0) {
                    anyZero = true;
                    grid[i][j] = 1;
                    best = max(best, sizeOf(grid, i, j));
                    grid[i][j] = 0;
                }

        // Step 2: koi 0 nahi → poora grid ek island
        return anyZero ? best : n * n;
    }

    int sizeOf(vector<vector<int>>& g, int r, int c) {
        int n = g.size(), cnt = 0;
        int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
        vector<vector<bool>> vis(n, vector<bool>(n, false));
        queue<pair<int, int>> q;
        q.push({r, c});
        vis[r][c] = true;
        while (!q.empty()) {
            auto [a, b] = q.front();
            q.pop();
            cnt++;
            for (int d = 0; d < 4; d++) {
                int x = a + dr[d], y = b + dc[d];
                if (x >= 0 && x < n && y >= 0 && y < n && g[x][y] == 1 && !vis[x][y]) {
                    vis[x][y] = true;
                    q.push({x, y});
                }
            }
        }
        return cnt;
    }
};

class Solution {
public:
    int numEnclaves(vector<vector<int>>& grid) {
        int n = grid.size(), m = grid[0].size();
        vector<vector<bool>> vis(n, vector<bool>(m, false));
        queue<pair<int, int>> q;

        // Step 1: border ke saare land cells ek saath queue me (multi-source)
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++)
                if ((i == 0 || j == 0 || i == n - 1 || j == m - 1) && grid[i][j] == 1) {
                    vis[i][j] = true;
                    q.push({i, j});
                }

        // Step 2: BFS → border se pahunchne wala har land "bhaag sakta"
        int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
        while (!q.empty()) {
            auto [r0, c0] = q.front();
            q.pop();
            for (int d = 0; d < 4; d++) {
                int r = r0 + dr[d], c = c0 + dc[d];
                if (r >= 0 && r < n && c >= 0 && c < m && grid[r][c] == 1 && !vis[r][c]) {
                    vis[r][c] = true;
                    q.push({r, c});
                }
            }
        }

        // Step 3: jo land visit nahi hua = enclave
        int count = 0;
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++)
                if (grid[i][j] == 1 && !vis[i][j]) count++;
        return count;
    }
};

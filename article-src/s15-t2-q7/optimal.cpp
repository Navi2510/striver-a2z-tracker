class Solution {
public:
    vector<vector<int>> updateMatrix(vector<vector<int>>& mat) {
        int n = mat.size(), m = mat[0].size();
        vector<vector<int>> dist(n, vector<int>(m, 0));
        vector<vector<bool>> vis(n, vector<bool>(m, false));

        // Step 1: saare 0 ek saath source (distance 0)
        queue<pair<int, int>> q;
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++)
                if (mat[i][j] == 0) {
                    q.push({i, j});
                    vis[i][j] = true;
                }

        // Step 2: BFS → har cell pehli baar jis distance pe mile, wahi sabse kam
        int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
        while (!q.empty()) {
            auto [r0, c0] = q.front();
            q.pop();
            for (int d = 0; d < 4; d++) {
                int r = r0 + dr[d], c = c0 + dc[d];
                if (r >= 0 && r < n && c >= 0 && c < m && !vis[r][c]) {
                    vis[r][c] = true;
                    dist[r][c] = dist[r0][c0] + 1;
                    q.push({r, c});
                }
            }
        }
        return dist;
    }
};

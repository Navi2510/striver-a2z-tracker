class Solution {
public:
    vector<vector<int>> updateMatrix(vector<vector<int>>& mat) {
        int n = mat.size(), m = mat[0].size();
        vector<vector<int>> res(n, vector<int>(m, 0));

        // Step 1: har 1 wale cell se alag BFS → pehla 0 kitni door
        int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++) {
                if (mat[i][j] == 0) continue;
                vector<vector<bool>> vis(n, vector<bool>(m, false));
                queue<array<int, 3>> q;
                q.push({i, j, 0});
                vis[i][j] = true;
                while (!q.empty()) {
                    auto [r0, c0, d0] = q.front();
                    q.pop();

                    if (mat[r0][c0] == 0) {   // Step 2: pehla 0 = sabse paas
                        res[i][j] = d0;
                        break;
                    }
                    for (int d = 0; d < 4; d++) {
                        int r = r0 + dr[d], c = c0 + dc[d];
                        if (r >= 0 && r < n && c >= 0 && c < m && !vis[r][c]) {
                            vis[r][c] = true;
                            q.push({r, c, d0 + 1});
                        }
                    }
                }
            }
        return res;
    }
};

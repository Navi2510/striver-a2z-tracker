class Solution {
public:
    vector<int> numOfIslands(int n, int m, vector<vector<int>>& operators) {
        vector<vector<int>> g(n, vector<int>(m, 0));
        vector<int> res;

        // Step 1: har operation ke baad poora grid dobara gino (BFS)
        for (auto& op : operators) {
            g[op[0]][op[1]] = 1;
            vector<vector<bool>> vis(n, vector<bool>(m, false));
            int cnt = 0;
            for (int i = 0; i < n; i++)
                for (int j = 0; j < m; j++)
                    if (g[i][j] == 1 && !vis[i][j]) {
                        cnt++;
                        bfs(i, j, g, vis);
                    }
            res.push_back(cnt);
        }
        return res;
    }

    void bfs(int r, int c, vector<vector<int>>& g, vector<vector<bool>>& vis) {
        int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
        queue<pair<int, int>> q;
        q.push({r, c});
        vis[r][c] = true;
        while (!q.empty()) {
            auto [a, b] = q.front();
            q.pop();
            for (int d = 0; d < 4; d++) {
                int x = a + dr[d], y = b + dc[d];
                if (x >= 0 && x < (int)g.size() && y >= 0 && y < (int)g[0].size() && g[x][y] == 1 && !vis[x][y]) {
                    vis[x][y] = true;
                    q.push({x, y});
                }
            }
        }
    }
};

class Solution {
public:
    int shortestPathBinaryMatrix(vector<vector<int>>& grid) {
        int n = grid.size();
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1) return -1;

        // Step 1: BFS (0,0) se; dist = path me cells
        vector<vector<int>> dist(n, vector<int>(n, 0));
        dist[0][0] = 1;
        queue<pair<int, int>> q;
        q.push({0, 0});

        while (!q.empty()) {
            auto [r0, c0] = q.front();
            q.pop();
            if (r0 == n - 1 && c0 == n - 1) return dist[r0][c0];

            // Step 2: 8 directions, khula (0) aur pehli baar → dist + 1
            for (int dr = -1; dr <= 1; dr++)
                for (int dc = -1; dc <= 1; dc++) {
                    int r = r0 + dr, c = c0 + dc;
                    if (r >= 0 && r < n && c >= 0 && c < n && grid[r][c] == 0 && dist[r][c] == 0) {
                        dist[r][c] = dist[r0][c0] + 1;
                        q.push({r, c});
                    }
                }
        }
        return -1;
    }
};

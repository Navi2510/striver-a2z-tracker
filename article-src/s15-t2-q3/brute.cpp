class Solution {
public:
    int orangesRotting(vector<vector<int>>& grid) {
        int n = grid.size(), m = grid[0].size(), minutes = 0;
        vector<vector<int>> g = grid;
        int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};

        while (true) {
            // Step 1: is minute me kaun kaun sadega (pure grid scan)
            vector<pair<int, int>> next;
            for (int i = 0; i < n; i++)
                for (int j = 0; j < m; j++)
                    if (g[i][j] == 2)
                        for (int d = 0; d < 4; d++) {
                            int r = i + dr[d], c = j + dc[d];
                            if (r >= 0 && r < n && c >= 0 && c < m && g[r][c] == 1) next.push_back({r, c});
                        }

            // Step 2: koi naya nahi → ruk jao
            if (next.empty()) break;
            for (auto [r, c] : next) g[r][c] = 2;
            minutes++;
        }

        // Step 3: fresh bacha → -1
        for (auto& row : g)
            for (int x : row)
                if (x == 1) return -1;
        return minutes;
    }
};

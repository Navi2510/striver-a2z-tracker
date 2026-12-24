class Solution {
public:
    int swimInWater(vector<vector<int>>& grid) {
        int n = grid.size();
        int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
        vector<vector<bool>> seen(n, vector<bool>(n, false));

        // Step 1: heap me {path ka max height, r, c}; sabse kam max wala pehle
        priority_queue<array<int, 3>, vector<array<int, 3>>, greater<>> pq;
        pq.push({grid[0][0], 0, 0});
        seen[0][0] = true;

        while (!pq.empty()) {
            auto [time, r, c] = pq.top();
            pq.pop();
            if (r == n - 1 && c == n - 1) return time;   // pehli baar pop = sabse kam time

            // Step 2: padosi pe time = max(abhi tak, uski height)
            for (int k = 0; k < 4; k++) {
                int x = r + dr[k], y = c + dc[k];
                if (x >= 0 && x < n && y >= 0 && y < n && !seen[x][y]) {
                    seen[x][y] = true;
                    pq.push({max(time, grid[x][y]), x, y});
                }
            }
        }
        return -1;
    }
};

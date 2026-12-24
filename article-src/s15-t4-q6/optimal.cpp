class Solution {
public:
    int minimumEffortPath(vector<vector<int>>& heights) {
        int n = heights.size(), m = heights[0].size();

        // Step 1: effort[r][c] = wahan tak ka sabse kam "max step"
        vector<vector<int>> eff(n, vector<int>(m, INT_MAX));
        eff[0][0] = 0;
        priority_queue<array<int, 3>, vector<array<int, 3>>, greater<>> pq;
        pq.push({0, 0, 0});
        int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};

        while (!pq.empty()) {
            auto [e, r0, c0] = pq.top();
            pq.pop();
            if (r0 == n - 1 && c0 == m - 1) return e;   // pehli baar nikla = sabse kam
            if (e > eff[r0][c0]) continue;

            // Step 2: Dijkstra, par cost = max(ab tak, is kadam ka farak)
            for (int d = 0; d < 4; d++) {
                int r = r0 + dr[d], c = c0 + dc[d];
                if (r < 0 || r >= n || c < 0 || c >= m) continue;
                int ne = max(e, abs(heights[r][c] - heights[r0][c0]));
                if (ne < eff[r][c]) {
                    eff[r][c] = ne;
                    pq.push({ne, r, c});
                }
            }
        }
        return 0;
    }
};

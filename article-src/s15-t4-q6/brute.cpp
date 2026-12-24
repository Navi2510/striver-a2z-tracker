class Solution {
public:
    int minimumEffortPath(vector<vector<int>>& heights) {
        // Step 1: answer 0 … 10^6 ke beech; binary search "kya effort ≤ k me pahunch sakte?"
        int lo = 0, hi = 1000000;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (canReach(heights, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    // Step 2: sirf wahi kadam jinka farak ≤ k → BFS se end tak pahunche?
    bool canReach(vector<vector<int>>& h, int k) {
        int n = h.size(), m = h[0].size();
        vector<vector<bool>> vis(n, vector<bool>(m, false));
        queue<pair<int, int>> q;
        q.push({0, 0});
        vis[0][0] = true;
        int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
        while (!q.empty()) {
            auto [r0, c0] = q.front();
            q.pop();
            if (r0 == n - 1 && c0 == m - 1) return true;
            for (int d = 0; d < 4; d++) {
                int r = r0 + dr[d], c = c0 + dc[d];
                if (r >= 0 && r < n && c >= 0 && c < m && !vis[r][c] && abs(h[r][c] - h[r0][c0]) <= k) {
                    vis[r][c] = true;
                    q.push({r, c});
                }
            }
        }
        return false;
    }
};

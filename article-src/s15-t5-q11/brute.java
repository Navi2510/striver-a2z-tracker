import java.util.*;

class Solution {
    public int swimInWater(int[][] grid) {
        int n = grid.length;

        // Step 1: time t pe sirf ≤ t height wale cells pe jaa sakte; t badhne se raaste badhte → binary search
        int lo = grid[0][0], hi = n * n - 1;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (canReach(grid, mid, 0, 0, new boolean[n][n])) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    // Step 2: DFS sirf ≤ t cells pe
    private boolean canReach(int[][] g, int t, int r, int c, boolean[][] vis) {
        int n = g.length;
        if (r < 0 || r >= n || c < 0 || c >= n || vis[r][c] || g[r][c] > t) return false;
        if (r == n - 1 && c == n - 1) return true;
        vis[r][c] = true;
        return canReach(g, t, r + 1, c, vis) || canReach(g, t, r - 1, c, vis) || canReach(g, t, r, c + 1, vis) || canReach(g, t, r, c - 1, vis);
    }
}

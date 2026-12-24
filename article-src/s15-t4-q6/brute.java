import java.util.*;

class Solution {
    public int minimumEffortPath(int[][] heights) {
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
    private boolean canReach(int[][] h, int k) {
        int n = h.length, m = h[0].length;
        boolean[][] vis = new boolean[n][m];
        Queue<int[]> q = new LinkedList<>();
        q.add(new int[] {0, 0});
        vis[0][0] = true;
        int[] dr = {-1, 1, 0, 0}, dc = {0, 0, -1, 1};
        while (!q.isEmpty()) {
            int[] c = q.poll();
            if (c[0] == n - 1 && c[1] == m - 1) return true;
            for (int d = 0; d < 4; d++) {
                int r = c[0] + dr[d], cc = c[1] + dc[d];
                if (r >= 0 && r < n && cc >= 0 && cc < m && !vis[r][cc] && Math.abs(h[r][cc] - h[c[0]][c[1]]) <= k) {
                    vis[r][cc] = true;
                    q.add(new int[] {r, cc});
                }
            }
        }
        return false;
    }
}

import java.util.*;

class Solution {
    public int minimumEffortPath(int[][] heights) {
        int n = heights.length, m = heights[0].length;

        // Step 1: effort[r][c] = wahan tak ka sabse kam "max step"
        int[][] eff = new int[n][m];
        for (int[] row : eff) Arrays.fill(row, Integer.MAX_VALUE);
        eff[0][0] = 0;
        PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> a[0] - b[0]);
        pq.add(new int[] {0, 0, 0});
        int[] dr = {-1, 1, 0, 0}, dc = {0, 0, -1, 1};

        while (!pq.isEmpty()) {
            int[] t = pq.poll();
            int e = t[0], r0 = t[1], c0 = t[2];
            if (r0 == n - 1 && c0 == m - 1) return e;   // pehli baar nikla = sabse kam
            if (e > eff[r0][c0]) continue;

            // Step 2: Dijkstra, par cost = max(ab tak, is kadam ka farak)
            for (int d = 0; d < 4; d++) {
                int r = r0 + dr[d], c = c0 + dc[d];
                if (r < 0 || r >= n || c < 0 || c >= m) continue;
                int ne = Math.max(e, Math.abs(heights[r][c] - heights[r0][c0]));
                if (ne < eff[r][c]) {
                    eff[r][c] = ne;
                    pq.add(new int[] {ne, r, c});
                }
            }
        }
        return 0;
    }
}

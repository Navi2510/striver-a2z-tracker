import java.util.*;

class Solution {
    public int swimInWater(int[][] grid) {
        int n = grid.length;
        int[] dr = {-1, 1, 0, 0}, dc = {0, 0, -1, 1};
        boolean[][] seen = new boolean[n][n];

        // Step 1: heap me {path ka max height, r, c}; sabse kam max wala pehle
        PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> a[0] - b[0]);
        pq.add(new int[] {grid[0][0], 0, 0});
        seen[0][0] = true;

        while (!pq.isEmpty()) {
            int[] t = pq.poll();
            int time = t[0], r = t[1], c = t[2];
            if (r == n - 1 && c == n - 1) return time;   // pehli baar pop = sabse kam time

            // Step 2: padosi pe time = max(abhi tak, uski height)
            for (int k = 0; k < 4; k++) {
                int x = r + dr[k], y = c + dc[k];
                if (x >= 0 && x < n && y >= 0 && y < n && !seen[x][y]) {
                    seen[x][y] = true;
                    pq.add(new int[] {Math.max(time, grid[x][y]), x, y});
                }
            }
        }
        return -1;
    }
}

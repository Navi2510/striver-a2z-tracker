import java.util.*;

class Solution {
    public int orangesRotting(int[][] grid) {
        int n = grid.length, m = grid[0].length, fresh = 0;
        int[][] g = new int[n][];
        for (int i = 0; i < n; i++) g[i] = grid[i].clone();

        // Step 1: saare sade oranges ek saath queue me (multi-source), fresh gino
        Queue<int[]> q = new LinkedList<>();
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++) {
                if (g[i][j] == 2) q.add(new int[] {i, j});
                else if (g[i][j] == 1) fresh++;
            }

        int[] dr = {-1, 1, 0, 0}, dc = {0, 0, -1, 1};
        int minutes = 0;
        while (!q.isEmpty() && fresh > 0) {
            // Step 2: ek level = ek minute
            int size = q.size();
            for (int k = 0; k < size; k++) {
                int[] c = q.poll();
                for (int d = 0; d < 4; d++) {
                    int r = c[0] + dr[d], cc = c[1] + dc[d];
                    if (r >= 0 && r < n && cc >= 0 && cc < m && g[r][cc] == 1) {
                        g[r][cc] = 2;   // ab sada
                        fresh--;
                        q.add(new int[] {r, cc});
                    }
                }
            }
            minutes++;
        }

        // Step 3: fresh bache → kabhi nahi sadenge
        return fresh == 0 ? minutes : -1;
    }
}

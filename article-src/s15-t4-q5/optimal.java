import java.util.*;

class Solution {
    public int shortestPathBinaryMatrix(int[][] grid) {
        int n = grid.length;
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1) return -1;

        // Step 1: BFS (0,0) se; dist = path me cells
        int[][] dist = new int[n][n];
        dist[0][0] = 1;
        Queue<int[]> q = new LinkedList<>();
        q.add(new int[] {0, 0});

        while (!q.isEmpty()) {
            int[] c = q.poll();
            if (c[0] == n - 1 && c[1] == n - 1) return dist[c[0]][c[1]];

            // Step 2: 8 directions, khula (0) aur pehli baar → dist + 1
            for (int dr = -1; dr <= 1; dr++)
                for (int dc = -1; dc <= 1; dc++) {
                    int r = c[0] + dr, cc = c[1] + dc;
                    if (r >= 0 && r < n && cc >= 0 && cc < n && grid[r][cc] == 0 && dist[r][cc] == 0) {
                        dist[r][cc] = dist[c[0]][c[1]] + 1;
                        q.add(new int[] {r, cc});
                    }
                }
        }
        return -1;
    }
}

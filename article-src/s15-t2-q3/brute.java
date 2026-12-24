import java.util.*;

class Solution {
    public int orangesRotting(int[][] grid) {
        int n = grid.length, m = grid[0].length, minutes = 0;
        int[][] g = new int[n][];
        for (int i = 0; i < n; i++) g[i] = grid[i].clone();
        int[] dr = {-1, 1, 0, 0}, dc = {0, 0, -1, 1};

        while (true) {
            // Step 1: is minute me kaun kaun sadega (pure grid scan)
            List<int[]> next = new ArrayList<>();
            for (int i = 0; i < n; i++)
                for (int j = 0; j < m; j++)
                    if (g[i][j] == 2)
                        for (int d = 0; d < 4; d++) {
                            int r = i + dr[d], c = j + dc[d];
                            if (r >= 0 && r < n && c >= 0 && c < m && g[r][c] == 1) next.add(new int[] {r, c});
                        }

            // Step 2: koi naya nahi → ruk jao
            if (next.isEmpty()) break;
            for (int[] p : next) g[p[0]][p[1]] = 2;
            minutes++;
        }

        // Step 3: fresh bacha → -1
        for (int[] row : g)
            for (int x : row)
                if (x == 1) return -1;
        return minutes;
    }
}

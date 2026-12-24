import java.util.*;

class Solution {
    public int numEnclaves(int[][] grid) {
        int n = grid.length, m = grid[0].length;
        boolean[][] vis = new boolean[n][m];
        Queue<int[]> q = new LinkedList<>();

        // Step 1: border ke saare land cells ek saath queue me (multi-source)
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++)
                if ((i == 0 || j == 0 || i == n - 1 || j == m - 1) && grid[i][j] == 1) {
                    vis[i][j] = true;
                    q.add(new int[] {i, j});
                }

        // Step 2: BFS → border se pahunchne wala har land "bhaag sakta"
        int[] dr = {-1, 1, 0, 0}, dc = {0, 0, -1, 1};
        while (!q.isEmpty()) {
            int[] c = q.poll();
            for (int d = 0; d < 4; d++) {
                int r = c[0] + dr[d], cc = c[1] + dc[d];
                if (r >= 0 && r < n && cc >= 0 && cc < m && grid[r][cc] == 1 && !vis[r][cc]) {
                    vis[r][cc] = true;
                    q.add(new int[] {r, cc});
                }
            }
        }

        // Step 3: jo land visit nahi hua = enclave
        int count = 0;
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++)
                if (grid[i][j] == 1 && !vis[i][j]) count++;
        return count;
    }
}

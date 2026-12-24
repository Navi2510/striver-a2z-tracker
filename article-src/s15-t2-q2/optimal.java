import java.util.*;

class Solution {
    public int numIslands(int[][] grid) {
        int n = grid.length, m = grid[0].length, count = 0;
        boolean[][] vis = new boolean[n][m];

        // Step 1: har unvisited land cell se DFS → ek island
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (grid[i][j] == 1 && !vis[i][j]) {
                    count++;
                    dfs(i, j, grid, vis);
                }
            }
        }
        return count;
    }

    private void dfs(int r, int c, int[][] g, boolean[][] vis) {
        // Step 2: bahar, paani ya visited → ruko
        if (r < 0 || r >= g.length || c < 0 || c >= g[0].length || g[r][c] == 0 || vis[r][c]) return;
        vis[r][c] = true;

        // Step 3: 8 directions me failo
        for (int dr = -1; dr <= 1; dr++)
            for (int dc = -1; dc <= 1; dc++) dfs(r + dr, c + dc, g, vis);
    }
}

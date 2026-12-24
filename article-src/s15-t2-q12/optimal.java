import java.util.*;

class Solution {
    public int countDistinctIslands(int[][] grid) {
        int n = grid.length, m = grid[0].length;
        boolean[][] vis = new boolean[n][m];
        Set<String> shapes = new HashSet<>();

        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++)
                if (grid[i][j] == 1 && !vis[i][j]) {
                    // Step 1: island ke har cell ko start (i, j) se relative likho → shape
                    StringBuilder shape = new StringBuilder();
                    dfs(grid, vis, i, j, i, j, shape);

                    // Step 2: same shape = same string → set me duplicates nahi
                    shapes.add(shape.toString());
                }
        return shapes.size();
    }

    private void dfs(int[][] g, boolean[][] vis, int r, int c, int r0, int c0, StringBuilder shape) {
        if (r < 0 || r >= g.length || c < 0 || c >= g[0].length || g[r][c] == 0 || vis[r][c]) return;
        vis[r][c] = true;
        shape.append(r - r0).append(',').append(c - c0).append(';');   // relative position
        dfs(g, vis, r - 1, c, r0, c0, shape);
        dfs(g, vis, r, c + 1, r0, c0, shape);
        dfs(g, vis, r + 1, c, r0, c0, shape);
        dfs(g, vis, r, c - 1, r0, c0, shape);
    }
}

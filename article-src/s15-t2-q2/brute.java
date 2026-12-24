import java.util.*;

class Solution {
    public int numIslands(int[][] grid) {
        int n = grid.length, m = grid[0].length, count = 0;
        boolean[][] vis = new boolean[n][m];

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (grid[i][j] == 1 && !vis[i][j]) {
                    // Step 1: naya land cell → naya island, BFS se poora island mark
                    count++;
                    Queue<int[]> q = new LinkedList<>();
                    q.add(new int[] {i, j});
                    vis[i][j] = true;
                    while (!q.isEmpty()) {
                        int[] c = q.poll();

                        // Step 2: 8 directions ke padosi
                        for (int dr = -1; dr <= 1; dr++) {
                            for (int dc = -1; dc <= 1; dc++) {
                                int r = c[0] + dr, cc = c[1] + dc;
                                if (r >= 0 && r < n && cc >= 0 && cc < m && grid[r][cc] == 1 && !vis[r][cc]) {
                                    vis[r][cc] = true;
                                    q.add(new int[] {r, cc});
                                }
                            }
                        }
                    }
                }
            }
        }
        return count;
    }
}

import java.util.*;

class Solution {
    public int largestIsland(int[][] grid) {
        int n = grid.length, best = 0;
        boolean anyZero = false;

        // Step 1: har 0 ko 1 karke dekho, island ka size BFS se, phir wapas 0
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                if (grid[i][j] == 0) {
                    anyZero = true;
                    grid[i][j] = 1;
                    best = Math.max(best, size(grid, i, j));
                    grid[i][j] = 0;
                }

        // Step 2: koi 0 nahi → poora grid ek island
        return anyZero ? best : n * n;
    }

    private int size(int[][] g, int r, int c) {
        int n = g.length, cnt = 0;
        int[] dr = {-1, 1, 0, 0}, dc = {0, 0, -1, 1};
        boolean[][] vis = new boolean[n][n];
        Queue<int[]> q = new LinkedList<>();
        q.add(new int[] {r, c});
        vis[r][c] = true;
        while (!q.isEmpty()) {
            int[] t = q.poll();
            cnt++;
            for (int d = 0; d < 4; d++) {
                int x = t[0] + dr[d], y = t[1] + dc[d];
                if (x >= 0 && x < n && y >= 0 && y < n && g[x][y] == 1 && !vis[x][y]) {
                    vis[x][y] = true;
                    q.add(new int[] {x, y});
                }
            }
        }
        return cnt;
    }
}

import java.util.*;

class Solution {
    public List<Integer> numOfIslands(int n, int m, int[][] operators) {
        int[][] g = new int[n][m];
        List<Integer> res = new ArrayList<>();

        // Step 1: har operation ke baad poora grid dobara gino (BFS)
        for (int[] op : operators) {
            g[op[0]][op[1]] = 1;
            boolean[][] vis = new boolean[n][m];
            int cnt = 0;
            for (int i = 0; i < n; i++)
                for (int j = 0; j < m; j++)
                    if (g[i][j] == 1 && !vis[i][j]) {
                        cnt++;
                        bfs(i, j, g, vis);
                    }
            res.add(cnt);
        }
        return res;
    }

    private void bfs(int r, int c, int[][] g, boolean[][] vis) {
        int[] dr = {-1, 1, 0, 0}, dc = {0, 0, -1, 1};
        Queue<int[]> q = new LinkedList<>();
        q.add(new int[] {r, c});
        vis[r][c] = true;
        while (!q.isEmpty()) {
            int[] t = q.poll();
            for (int d = 0; d < 4; d++) {
                int x = t[0] + dr[d], y = t[1] + dc[d];
                if (x >= 0 && x < g.length && y >= 0 && y < g[0].length && g[x][y] == 1 && !vis[x][y]) {
                    vis[x][y] = true;
                    q.add(new int[] {x, y});
                }
            }
        }
    }
}

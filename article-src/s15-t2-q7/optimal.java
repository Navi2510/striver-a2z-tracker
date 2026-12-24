import java.util.*;

class Solution {
    public int[][] updateMatrix(int[][] mat) {
        int n = mat.length, m = mat[0].length;
        int[][] dist = new int[n][m];
        boolean[][] vis = new boolean[n][m];

        // Step 1: saare 0 ek saath source (distance 0)
        Queue<int[]> q = new LinkedList<>();
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++)
                if (mat[i][j] == 0) {
                    q.add(new int[] {i, j});
                    vis[i][j] = true;
                }

        // Step 2: BFS → har cell pehli baar jis distance pe mile, wahi sabse kam
        int[] dr = {-1, 1, 0, 0}, dc = {0, 0, -1, 1};
        while (!q.isEmpty()) {
            int[] c = q.poll();
            for (int d = 0; d < 4; d++) {
                int r = c[0] + dr[d], cc = c[1] + dc[d];
                if (r >= 0 && r < n && cc >= 0 && cc < m && !vis[r][cc]) {
                    vis[r][cc] = true;
                    dist[r][cc] = dist[c[0]][c[1]] + 1;
                    q.add(new int[] {r, cc});
                }
            }
        }
        return dist;
    }
}

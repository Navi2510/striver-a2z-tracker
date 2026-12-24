import java.util.*;

class Solution {
    public int[][] updateMatrix(int[][] mat) {
        int n = mat.length, m = mat[0].length;
        int[][] res = new int[n][m];

        // Step 1: har 1 wale cell se alag BFS → pehla 0 kitni door
        int[] dr = {-1, 1, 0, 0}, dc = {0, 0, -1, 1};
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++) {
                if (mat[i][j] == 0) continue;
                boolean[][] vis = new boolean[n][m];
                Queue<int[]> q = new LinkedList<>();
                q.add(new int[] {i, j, 0});
                vis[i][j] = true;
                while (!q.isEmpty()) {
                    int[] c = q.poll();

                    if (mat[c[0]][c[1]] == 0) {   // Step 2: pehla 0 = sabse paas
                        res[i][j] = c[2];
                        break;
                    }
                    for (int d = 0; d < 4; d++) {
                        int r = c[0] + dr[d], cc = c[1] + dc[d];
                        if (r >= 0 && r < n && cc >= 0 && cc < m && !vis[r][cc]) {
                            vis[r][cc] = true;
                            q.add(new int[] {r, cc, c[2] + 1});
                        }
                    }
                }
            }
        return res;
    }
}

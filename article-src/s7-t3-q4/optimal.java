import java.util.*;

class Solution {
    private static final int[] DR = {1, 0, 0, -1};   // D, L, R, U ke row/col changes (alphabetical)
    private static final int[] DC = {0, -1, 1, 0};
    private static final char[] DIR = {'D', 'L', 'R', 'U'};
    private void solve(int r, int c, int[][] m, boolean[][] vis, StringBuilder path, List<String> ans) {
        int n = m.length;
        if (r == n - 1 && c == n - 1) {   // base case: exit → save
            ans.add(path.toString());
            return;
        }

        vis[r][c] = true;   // Step 1: mark

        for (int k = 0; k < 4; k++) {   // Step 2: chaaron directions ek loop me
            int nr = r + DR[k], nc = c + DC[k];
            // andar, khula, aur visited nahi
            if (nr >= 0 && nc >= 0 && nr < n && nc < n && !vis[nr][nc] && m[nr][nc] == 1) {
                path.append(DIR[k]);
                solve(nr, nc, m, vis, path, ans);
                path.deleteCharAt(path.length() - 1);
            }
        }

        vis[r][c] = false;   // Step 3: backtrack
    }

    public List<String> findPath(int[][] mat) {
        List<String> ans = new ArrayList<>();
        int n = mat.length;
        if (mat[0][0] == 0 || mat[n - 1][n - 1] == 0) return ans;   // start/end band → khaali
        solve(0, 0, mat, new boolean[n][n], new StringBuilder(), ans);
        return ans;
    }
}

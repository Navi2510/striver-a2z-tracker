import java.util.*;

class Solution {
    private void solve(int r, int c, int[][] m, boolean[][] vis, StringBuilder path, List<String> ans) {
        int n = m.length;
        if (r == n - 1 && c == n - 1) { ans.add(path.toString()); return; }   // reached the exit
        vis[r][c] = true;
        // try moves in alphabetical order: D, L, R, U
        if (r + 1 < n && !vis[r + 1][c] && m[r + 1][c] == 1) { path.append('D'); solve(r + 1, c, m, vis, path, ans); path.deleteCharAt(path.length() - 1); }
        if (c - 1 >= 0 && !vis[r][c - 1] && m[r][c - 1] == 1) { path.append('L'); solve(r, c - 1, m, vis, path, ans); path.deleteCharAt(path.length() - 1); }
        if (c + 1 < n && !vis[r][c + 1] && m[r][c + 1] == 1) { path.append('R'); solve(r, c + 1, m, vis, path, ans); path.deleteCharAt(path.length() - 1); }
        if (r - 1 >= 0 && !vis[r - 1][c] && m[r - 1][c] == 1) { path.append('U'); solve(r - 1, c, m, vis, path, ans); path.deleteCharAt(path.length() - 1); }
        vis[r][c] = false;                                     // backtrack
    }
    public List<String> findPath(int[][] mat) {
        List<String> ans = new ArrayList<>();
        int n = mat.length;
        if (mat[0][0] == 0 || mat[n - 1][n - 1] == 0) return ans;
        solve(0, 0, mat, new boolean[n][n], new StringBuilder(), ans);
        return ans;
    }
}

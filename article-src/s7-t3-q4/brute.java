import java.util.*;

class Solution {
    private void solve(int r, int c, int[][] m, boolean[][] vis, StringBuilder path, List<String> ans) {
        int n = m.length;
        if (r == n - 1 && c == n - 1) {   // base case: exit pe → path save
            ans.add(path.toString());
            return;
        }

        vis[r][c] = true;   // Step 1: is cell ko path pe mark

        if (r + 1 < n && !vis[r + 1][c] && m[r + 1][c] == 1) {   // Step 2: D, L, R, U order me (sorted answers)
            path.append('D');
            solve(r + 1, c, m, vis, path, ans);
            path.deleteCharAt(path.length() - 1);
        }

        if (c - 1 >= 0 && !vis[r][c - 1] && m[r][c - 1] == 1) {
            path.append('L');
            solve(r, c - 1, m, vis, path, ans);
            path.deleteCharAt(path.length() - 1);
        }

        if (c + 1 < n && !vis[r][c + 1] && m[r][c + 1] == 1) {
            path.append('R');
            solve(r, c + 1, m, vis, path, ans);
            path.deleteCharAt(path.length() - 1);
        }

        if (r - 1 >= 0 && !vis[r - 1][c] && m[r - 1][c] == 1) {
            path.append('U');
            solve(r - 1, c, m, vis, path, ans);
            path.deleteCharAt(path.length() - 1);
        }

        vis[r][c] = false;   // Step 3: backtrack
    }

    public List<String> findPath(int[][] mat) {
        List<String> ans = new ArrayList<>();
        int n = mat.length;
        if (mat[0][0] == 0 || mat[n - 1][n - 1] == 0) return ans;   // start ya end band → koi path nahi
        solve(0, 0, mat, new boolean[n][n], new StringBuilder(), ans);
        return ans;
    }
}

class Solution {
public:
    int DR[4] = {1, 0, 0, -1};
    int DC[4] = {0, -1, 1, 0};
    char DIR[4] = {'D', 'L', 'R', 'U'};                        // alphabetical order
    void solve(int r, int c, vector<vector<int>>& m, vector<vector<bool>>& vis, string& path, vector<string>& ans) {
        int n = m.size();
        if (r == n - 1 && c == n - 1) { ans.push_back(path); return; }
        vis[r][c] = true;
        for (int k = 0; k < 4; k++) {                          // one loop instead of four ifs
            int nr = r + DR[k], nc = c + DC[k];
            if (nr >= 0 && nc >= 0 && nr < n && nc < n && !vis[nr][nc] && m[nr][nc] == 1) {
                path += DIR[k];
                solve(nr, nc, m, vis, path, ans);
                path.pop_back();
            }
        }
        vis[r][c] = false;
    }
    vector<string> findPath(vector<vector<int>>& mat) {
        vector<string> ans;
        int n = mat.size();
        if (mat[0][0] == 0 || mat[n - 1][n - 1] == 0) return ans;
        vector<vector<bool>> vis(n, vector<bool>(n, false));
        string path;
        solve(0, 0, mat, vis, path, ans);
        return ans;
    }
};

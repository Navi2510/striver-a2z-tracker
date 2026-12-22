class Solution {
public:
    int DR[4] = {1, 0, 0, -1};   // D, L, R, U ke row/col changes (alphabetical)
    int DC[4] = {0, -1, 1, 0};
    char DIR[4] = {'D', 'L', 'R', 'U'};
    void solve(int r, int c, vector<vector<int>>& m, vector<vector<bool>>& vis, string& path, vector<string>& ans) {
        int n = m.size();
        if (r == n - 1 && c == n - 1) { ans.push_back(path); return; }   // base case: exit → save
        vis[r][c] = true;   // Step 1: mark
        for (int k = 0; k < 4; k++) {   // Step 2: chaaron directions ek loop me
            int nr = r + DR[k], nc = c + DC[k];
            if (nr >= 0 && nc >= 0 && nr < n && nc < n && !vis[nr][nc] && m[nr][nc] == 1) {   // andar, khula, aur visited nahi
                path += DIR[k];
                solve(nr, nc, m, vis, path, ans);
                path.pop_back();
            }
        }
        vis[r][c] = false;   // Step 3: backtrack
    }
    vector<string> findPath(vector<vector<int>>& mat) {
        vector<string> ans;
        int n = mat.size();
        if (mat[0][0] == 0 || mat[n - 1][n - 1] == 0) return ans;   // start/end band → khaali
        vector<vector<bool>> vis(n, vector<bool>(n, false));
        string path;
        solve(0, 0, mat, vis, path, ans);
        return ans;
    }
};

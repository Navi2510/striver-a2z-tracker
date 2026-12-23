class Solution {
public:
    void solve(int r, int c, vector<vector<int>>& m, vector<vector<bool>>& vis, string& path, vector<string>& ans) {
        int n = m.size();
        if (r == n - 1 && c == n - 1) {   // base case: exit pe → path save
            ans.push_back(path);
            return;
        }

        vis[r][c] = true;   // Step 1: is cell ko path pe mark

        if (r + 1 < n && !vis[r + 1][c] && m[r + 1][c] == 1) {   // Step 2: D, L, R, U order me (sorted answers)
            path += 'D';
            solve(r + 1, c, m, vis, path, ans);
            path.pop_back();
        }

        if (c - 1 >= 0 && !vis[r][c - 1] && m[r][c - 1] == 1) {
            path += 'L';
            solve(r, c - 1, m, vis, path, ans);
            path.pop_back();
        }

        if (c + 1 < n && !vis[r][c + 1] && m[r][c + 1] == 1) {
            path += 'R';
            solve(r, c + 1, m, vis, path, ans);
            path.pop_back();
        }

        if (r - 1 >= 0 && !vis[r - 1][c] && m[r - 1][c] == 1) {
            path += 'U';
            solve(r - 1, c, m, vis, path, ans);
            path.pop_back();
        }

        vis[r][c] = false;   // Step 3: backtrack
    }

    vector<string> findPath(vector<vector<int>>& mat) {
        vector<string> ans;
        int n = mat.size();
        if (mat[0][0] == 0 || mat[n - 1][n - 1] == 0) return ans;   // start ya end band → koi path nahi
        vector<vector<bool>> vis(n, vector<bool>(n, false));
        string path;
        solve(0, 0, mat, vis, path, ans);
        return ans;
    }
};

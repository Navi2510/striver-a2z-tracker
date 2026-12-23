class Solution {
public:
    vector<int> findPeakGrid(vector<vector<int>>& mat) {
        int n = mat.size(), m = mat[0].size();

        for (int i = 0; i < n; i++) {   // Step 1: har cell
            for (int j = 0; j < m; j++) {
                int v = mat[i][j];
                bool up = i == 0 || mat[i - 1][j] < v;   // upar chhota? (bahar = -1)
                bool down = i == n - 1 || mat[i + 1][j] < v;
                bool left = j == 0 || mat[i][j - 1] < v;
                bool right = j == m - 1 || mat[i][j + 1] < v;

                if (up && down && left && right) return {i, j};   // Step 2: chaaron chhote → peak
            }
        }

        return {-1, -1};
    }
};

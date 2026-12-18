class Solution {
public:
    void setZeroes(vector<vector<int>>& matrix) {
        int n = matrix.size(), m = matrix[0].size();
        vector<vector<int>> copy = matrix;                     // read zeros from the original
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (copy[i][j] == 0) {
                    for (int c = 0; c < m; c++) matrix[i][c] = 0;   // whole row
                    for (int r = 0; r < n; r++) matrix[r][j] = 0;   // whole column
                }
            }
        }
    }
};

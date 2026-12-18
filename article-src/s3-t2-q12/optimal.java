class Solution {
    public void rotate(int[][] matrix) {
        int n = matrix.length;
        for (int i = 0; i < n; i++) {                          // 1. transpose: swap across the diagonal
            for (int j = i + 1; j < n; j++) {
                int t = matrix[i][j]; matrix[i][j] = matrix[j][i]; matrix[j][i] = t;
            }
        }
        for (int i = 0; i < n; i++) {                          // 2. reverse every row
            for (int l = 0, r = n - 1; l < r; l++, r--) {
                int t = matrix[i][l]; matrix[i][l] = matrix[i][r]; matrix[i][r] = t;
            }
        }
    }
}

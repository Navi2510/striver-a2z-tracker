class Solution {
    public void rotate(int[][] matrix) {
        int n = matrix.length;
        int[][] ans = new int[n][n];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                ans[j][n - 1 - i] = matrix[i][j];   // Step 1: (i,j) → (j, n-1-i): row 0 last column banta
            }
        }

        for (int i = 0; i < n; i++) matrix[i] = ans[i];   // Step 2: wapas copy
    }
}

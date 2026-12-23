class Solution {
    public void setZeroes(int[][] matrix) {
        int n = matrix.length, m = matrix[0].length;
        int[][] copy = new int[n][];

        for (int i = 0; i < n; i++) copy[i] = matrix[i].clone();   // Step 1: copy banao (zeros original se padhne ke liye)
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (copy[i][j] == 0) {                              // Step 2: original zero mila
                    for (int c = 0; c < m; c++) matrix[i][c] = 0;   // poori row 0
                    for (int r = 0; r < n; r++) matrix[r][j] = 0;   // poora column 0
                }
            }
        }
    }
}

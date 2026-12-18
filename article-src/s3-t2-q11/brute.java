class Solution {
    public void setZeroes(int[][] matrix) {
        int n = matrix.length, m = matrix[0].length;
        int[][] copy = new int[n][];
        for (int i = 0; i < n; i++) copy[i] = matrix[i].clone();   // read zeros from the original
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (copy[i][j] == 0) {
                    for (int c = 0; c < m; c++) matrix[i][c] = 0;   // whole row
                    for (int r = 0; r < n; r++) matrix[r][j] = 0;   // whole column
                }
            }
        }
    }
}

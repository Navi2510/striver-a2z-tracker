class Solution {
    public int[] findPeakGrid(int[][] mat) {
        int n = mat.length, m = mat[0].length;

        for (int i = 0; i < n; i++) {   // Step 1: har cell
            for (int j = 0; j < m; j++) {
                int v = mat[i][j];
                boolean up = i == 0 || mat[i - 1][j] < v;   // upar chhota? (bahar = -1)
                boolean down = i == n - 1 || mat[i + 1][j] < v;
                boolean left = j == 0 || mat[i][j - 1] < v;
                boolean right = j == m - 1 || mat[i][j + 1] < v;

                // Step 2: chaaron chhote → peak
                if (up && down && left && right) return new int[] {i, j};
            }
        }

        return new int[] {-1, -1};
    }
}

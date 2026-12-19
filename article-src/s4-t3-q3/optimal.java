class Solution {
    public boolean searchMatrix(int[][] matrix, int target) {
        int n = matrix.length, m = matrix[0].length;
        int row = 0, col = m - 1;                     // top-right corner
        while (row < n && col >= 0) {
            if (matrix[row][col] == target) return true;
            if (matrix[row][col] < target) row++;     // everything left in this row is smaller
            else col--;                               // everything below in this column is bigger
        }
        return false;
    }
}

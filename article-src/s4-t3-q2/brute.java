class Solution {
    public boolean searchMatrix(int[][] matrix, int target) {
        for (int[] row : matrix)
            for (int v : row)
                if (v == target) return true;
        return false;
    }
}

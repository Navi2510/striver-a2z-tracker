class Solution {
    private boolean bs(int[] row, int target) {
        int low = 0, high = row.length - 1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (row[mid] == target) return true;   // row ke andar binary search
            if (row[mid] < target)
                low = mid + 1;
            else
                high = mid - 1;
        }

        return false;
    }

    public boolean searchMatrix(int[][] matrix, int target) {
        int m = matrix[0].length;

        for (int[] row : matrix) {   // Step 1: har row

            if (row[0] <= target && target <= row[m - 1]) {   // Step 2: target is row ki range me → sirf yahi row

                return bs(row, target);   // Step 3: usme binary search
            }
        }

        return false;
    }
}

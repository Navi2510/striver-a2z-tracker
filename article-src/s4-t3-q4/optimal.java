class Solution {
    private int maxRow(int[][] mat, int col) {
        int best = 0;
        for (int i = 1; i < mat.length; i++)
            if (mat[i][col] > mat[best][col]) best = i;   // column ki sabse badi value ki row
        return best;
    }

    public int[] findPeakGrid(int[][] mat) {
        int m = mat[0].length;

        int low = 0, high = m - 1;   // Step 1: columns pe binary search
        while (low <= high) {
            int mid = low + (high - low) / 2;

            int row = maxRow(mat, mid);                         // Step 2: mid column ka max → upar/neeche se already bada
            int left = mid - 1 >= 0 ? mat[row][mid - 1] : -1;   // left/right neighbour (bahar = -1)
            int right = mid + 1 < m ? mat[row][mid + 1] : -1;
            int v = mat[row][mid];

            if (v > left && v > right) return new int[] {row, mid};   // Step 3: dono se bada → peak
            if (v < left)
                high = mid - 1;   // left bada → peak left me
            else
                low = mid + 1;   // warna right chadho
        }

        return new int[] {-1, -1};
    }
}

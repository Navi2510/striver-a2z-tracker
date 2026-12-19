class Solution {
    // number of values <= x in a sorted row (= upper bound)
    private int upperBound(int[] row, int x) {
        int low = 0, high = row.length - 1, ans = row.length;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (row[mid] > x) { ans = mid; high = mid - 1; }
            else low = mid + 1;
        }
        return ans;
    }

    private int countSmallEqual(int[][] mat, int x) {
        int cnt = 0;
        for (int[] row : mat) cnt += upperBound(row, x);
        return cnt;
    }

    public int median(int[][] mat) {
        int n = mat.length, m = mat[0].length;
        int low = Integer.MAX_VALUE, high = Integer.MIN_VALUE;
        for (int[] row : mat) { low = Math.min(low, row[0]); high = Math.max(high, row[m - 1]); }
        int req = (n * m) / 2;                        // median has exactly req values before it
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (countSmallEqual(mat, mid) <= req) low = mid + 1;   // too few values <= mid
            else high = mid - 1;
        }
        return low;                                   // smallest x with count(<= x) > req
    }
}

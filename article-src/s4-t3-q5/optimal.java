class Solution {
    private int upperBound(int[] row, int x) {
        int low = 0, high = row.length - 1, ans = row.length;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (row[mid] > x) {   // upper bound = row me <= x kitne
                ans = mid;
                high = mid - 1;
            } else low = mid + 1;
        }

        return ans;
    }

    private int countSmallEqual(int[][] mat, int x) {
        int cnt = 0;
        for (int[] row : mat) cnt += upperBound(row, x);   // har row ka count jodo
        return cnt;
    }

    public int median(int[][] mat) {
        int n = mat.length, m = mat[0].length;
        int low = Integer.MAX_VALUE, high = Integer.MIN_VALUE;

        for (int[] row : mat) {   // Step 1: value range: sabse chhota first .. sabse bada last
            low = Math.min(low, row[0]);
            high = Math.max(high, row[m - 1]);
        }

        int req = (n * m) / 2;   // median se pehle exactly req values
        while (low <= high) {
            int mid = low + (high - low) / 2;

            if (countSmallEqual(mat, mid) <= req)

                low = mid + 1;   // Step 2: <= mid wale kam → bada x chahiye
            else
                high = mid - 1;   // zyada → ye ya chhota answer
        }

        return low;   // Step 3: sabse chhota x jiske <= wale req se zyada
    }
}

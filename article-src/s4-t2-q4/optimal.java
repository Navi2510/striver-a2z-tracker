class Solution {
    private boolean possible(int[] bloomDay, int day, int m, int k) {
        int cnt = 0, bouquets = 0;
        for (int d : bloomDay) {
            if (d <= day) cnt++;
            else { bouquets += cnt / k; cnt = 0; }
        }
        bouquets += cnt / k;
        return bouquets >= m;
    }

    public int minDays(int[] bloomDay, int m, int k) {
        if ((long) m * k > bloomDay.length) return -1;   // not enough flowers
        int low = Integer.MAX_VALUE, high = Integer.MIN_VALUE;
        for (int d : bloomDay) { low = Math.min(low, d); high = Math.max(high, d); }
        int ans = -1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (possible(bloomDay, mid, m, k)) {
                ans = mid;                            // works: try an earlier day
                high = mid - 1;
            } else {
                low = mid + 1;
            }
        }
        return ans;
    }
}

class Solution {
    // can we make m bouquets of k adjacent flowers on this day?
    private boolean possible(int[] bloomDay, int day, int m, int k) {
        int cnt = 0, bouquets = 0;
        for (int d : bloomDay) {
            if (d <= day) cnt++;                      // bloomed: extend the run
            else { bouquets += cnt / k; cnt = 0; }    // run broken
        }
        bouquets += cnt / k;
        return bouquets >= m;
    }

    public int minDays(int[] bloomDay, int m, int k) {
        if ((long) m * k > bloomDay.length) return -1;   // not enough flowers
        int mini = Integer.MAX_VALUE, maxi = Integer.MIN_VALUE;
        for (int d : bloomDay) { mini = Math.min(mini, d); maxi = Math.max(maxi, d); }
        for (int day = mini; day <= maxi; day++) {
            if (possible(bloomDay, day, m, k)) return day;
        }
        return -1;
    }
}

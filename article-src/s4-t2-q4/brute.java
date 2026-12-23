class Solution {
    private boolean possible(int[] bloomDay, int day, int m, int k) {
        int cnt = 0, bouquets = 0;
        for (int d : bloomDay) {
            if (d <= day)
                cnt++;   // khil gaya → run badhao
            else {       // run toota → run/k bouquets
                bouquets += cnt / k;
                cnt = 0;
            }
        }

        bouquets += cnt / k;   // last run bhi gino
        return bouquets >= m;
    }

    public int minDays(int[] bloomDay, int m, int k) {
        if ((long) m * k > bloomDay.length) return -1;   // Step 1: phool hi kam → -1
        int mini = Integer.MAX_VALUE, maxi = Integer.MIN_VALUE;
        for (int d : bloomDay) {
            mini = Math.min(mini, d);
            maxi = Math.max(maxi, d);
        }

        for (int day = mini; day <= maxi; day++) {           // Step 2: min se max din tak har din try
            if (possible(bloomDay, day, m, k)) return day;   // pehla din jo chale
        }

        return -1;
    }
}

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
        if ((long) m * k > bloomDay.length) return -1;   // Step 1: phool kam → -1
        int low = Integer.MAX_VALUE, high = Integer.MIN_VALUE;
        for (int d : bloomDay) {
            low = Math.min(low, d);
            high = Math.max(high, d);
        }

        int ans = -1;   // Step 2: answer ki range: min..max din

        while (low <= high) {   // Step 3: range pe binary search
            int mid = low + (high - low) / 2;
            if (possible(bloomDay, mid, m, k)) {   // is din tak m bouquet ban jaate?
                ans = mid;                         // chalta hai → save, aur chhota try karo
                high = mid - 1;                    // left (chhote) me dhoondo
            } else {
                low = mid + 1;   // nahi chala → bada chahiye
            }
        }

        return ans;   // Step 4
    }
}

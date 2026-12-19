class Solution {
    // total hours to eat all piles at speed k
    private long hours(int[] piles, int k) {
        long total = 0;
        for (int p : piles) total += (p + (long) k - 1) / k;   // ceil(p / k)
        return total;
    }

    public int minEatingSpeed(int[] piles, int h) {
        int maxPile = 0;
        for (int p : piles) maxPile = Math.max(maxPile, p);
        int low = 1, high = maxPile, ans = -1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            int x = mid;
            if (hours(piles, x) <= h) {
                ans = mid;                            // works: try a smaller value
                high = mid - 1;
            } else {
                low = mid + 1;                        // fails: need a bigger value
            }
        }
        return ans;
    }
}

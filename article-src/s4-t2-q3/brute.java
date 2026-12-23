class Solution {
    private long hours(int[] piles, int k) {
        long total = 0;
        for (int p : piles) total += (p + (long) k - 1) / k;   // ceil(p / k) = (p + k - 1) / k
        return total;
    }

    public int minEatingSpeed(int[] piles, int h) {
        int maxPile = 0;   // Step 1: sabse badi pile = max speed
        for (int p : piles) maxPile = Math.max(maxPile, p);

        for (int x = 1; x <= maxPile; x++) {      // Step 2: speed 1 se try
            if (hours(piles, x) <= h) return x;   // pehli speed jo h me khatam kare
        }

        return -1;
    }
}

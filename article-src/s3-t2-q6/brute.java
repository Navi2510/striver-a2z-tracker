class Solution {
    public int maxProfit(int[] prices) {
        int n = prices.length, best = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har buy din

            for (int j = i + 1; j < n; j++) {                   // Step 2: baad ka har sell din
                best = Math.max(best, prices[j] - prices[i]);   // profit = sell - buy
            }
        }

        return best;
    }
}

class Solution {
    public int maxProfit(int[] prices) {
        int n = prices.length, best = 0;
        for (int i = 0; i < n; i++) {                       // buy day
            for (int j = i + 1; j < n; j++) {               // sell day
                best = Math.max(best, prices[j] - prices[i]);
            }
        }
        return best;
    }
}

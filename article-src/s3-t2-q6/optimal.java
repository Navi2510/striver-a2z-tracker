class Solution {
    public int maxProfit(int[] prices) {
        int mini = prices[0], best = 0;
        for (int i = 1; i < prices.length; i++) {
            best = Math.max(best, prices[i] - mini);        // sell today, bought at the cheapest so far
            mini = Math.min(mini, prices[i]);
        }
        return best;
    }
}

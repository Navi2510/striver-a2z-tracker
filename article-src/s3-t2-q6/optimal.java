class Solution {
    public int maxProfit(int[] prices) {
        int mini = prices[0], best = 0;   // Step 1: ab tak ka sabse sasta + best profit

        for (int i = 1; i < prices.length; i++) {      // Step 2: har din bechne ka socho
            best = Math.max(best, prices[i] - mini);   // aaj becho, sabse saste pe kharida tha: 6 - 1 = 5

            mini = Math.min(mini, prices[i]);   // Step 3: sabse sasta update
        }

        return best;
    }
}

class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int mini = prices[0], best = 0;
        for (int i = 1; i < prices.size(); i++) {
            best = max(best, prices[i] - mini);             // sell today, bought at the cheapest so far
            mini = min(mini, prices[i]);
        }
        return best;
    }
};

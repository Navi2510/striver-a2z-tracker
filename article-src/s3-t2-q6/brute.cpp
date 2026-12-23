class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n = prices.size(), best = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har buy din

            for (int j = i + 1; j < n; j++) {              // Step 2: baad ka har sell din
                best = max(best, prices[j] - prices[i]);   // profit = sell - buy
            }
        }

        return best;
    }
};

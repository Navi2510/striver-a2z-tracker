class Solution {
public:
    vector<int> minCoins(int V) {
        vector<int> coins = {1, 2, 5, 10, 20, 50, 100, 200, 500, 2000};
        vector<int> ans;

        // Step 1: sabse bade coin se shuru
        for (int i = coins.size() - 1; i >= 0; i--) {
            // Step 2: jitni baar ye coin fit ho, utni baar lo
            while (V >= coins[i]) {
                V -= coins[i];
                ans.push_back(coins[i]);
            }
        }
        return ans;
    }
};

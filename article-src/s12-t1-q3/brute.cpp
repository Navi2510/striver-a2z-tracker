class Solution {
public:
    vector<int> minCoins(int V) {
        vector<int> coins = {1, 2, 5, 10, 20, 50, 100, 200, 500, 2000};
        vector<int> ans;

        // Step 1: jab tak V bacha hai
        while (V > 0) {
            // Step 2: har baar poori list me sabse bada coin dhoondo jo V se chhota/barabar
            int best = 0;
            for (int c : coins) {
                if (c <= V) best = max(best, c);
            }

            // Step 3: ek coin lo
            ans.push_back(best);
            V -= best;
        }
        return ans;
    }
};

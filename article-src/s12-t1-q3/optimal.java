import java.util.*;

class Solution {
    public List<Integer> minCoins(int V) {
        int[] coins = {1, 2, 5, 10, 20, 50, 100, 200, 500, 2000};
        List<Integer> ans = new ArrayList<>();

        // Step 1: sabse bade coin se shuru
        for (int i = coins.length - 1; i >= 0; i--) {
            // Step 2: jitni baar ye coin fit ho, utni baar lo
            while (V >= coins[i]) {
                V -= coins[i];
                ans.add(coins[i]);
            }
        }
        return ans;
    }
}

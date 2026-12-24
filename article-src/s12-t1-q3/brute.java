import java.util.*;

class Solution {
    public List<Integer> minCoins(int V) {
        int[] coins = {1, 2, 5, 10, 20, 50, 100, 200, 500, 2000};
        List<Integer> ans = new ArrayList<>();

        // Step 1: jab tak V bacha hai
        while (V > 0) {
            // Step 2: har baar poori list me sabse bada coin dhoondo jo V se chhota/barabar
            int best = 0;
            for (int c : coins) {
                if (c <= V) best = Math.max(best, c);
            }

            // Step 3: ek coin lo
            ans.add(best);
            V -= best;
        }
        return ans;
    }
}

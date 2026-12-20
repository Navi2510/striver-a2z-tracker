import java.util.*;

class Solution {
    public int maxScore(int[] cardPoints, int k) {
        int n = cardPoints.length, best = 0;
        for (int left = 0; left <= k; left++) {            // take `left` from the front, k-left from the back
            int sum = 0;
            for (int i = 0; i < left; i++) sum += cardPoints[i];
            for (int i = 0; i < k - left; i++) sum += cardPoints[n - 1 - i];
            best = Math.max(best, sum);
        }
        return best;
    }
}

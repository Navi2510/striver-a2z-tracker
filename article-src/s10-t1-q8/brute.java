import java.util.*;

class Solution {
    public int maxScore(int[] cardPoints, int k) {
        int n = cardPoints.length, best = 0;

        for (int left = 0; left <= k; left++) {   // Step 1: front se kitne (L), baaki back se
            int sum = 0;
            for (int i = 0; i < left; i++) sum += cardPoints[i];   // front ke L cards jodo
            // back ke k-L cards jodo
            for (int i = 0; i < k - left; i++) sum += cardPoints[n - 1 - i];

            best = Math.max(best, sum);   // Step 2: best
        }

        return best;
    }
}

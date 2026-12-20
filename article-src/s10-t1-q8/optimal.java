import java.util.*;

class Solution {
    public int maxScore(int[] cardPoints, int k) {
        int n = cardPoints.length, sum = 0;
        for (int i = 0; i < k; i++) sum += cardPoints[i];  // all k from the front
        int best = sum;
        for (int i = 1; i <= k; i++) {                     // give back one front card, take one back card
            sum -= cardPoints[k - i];
            sum += cardPoints[n - i];
            best = Math.max(best, sum);
        }
        return best;
    }
}

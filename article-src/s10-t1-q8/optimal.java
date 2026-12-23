import java.util.*;

class Solution {
    public int maxScore(int[] cardPoints, int k) {
        int n = cardPoints.length, sum = 0;

        for (int i = 0; i < k; i++) sum += cardPoints[i];   // Step 1: pehle saare k front se
        int best = sum;

        for (int i = 1; i <= k; i++) {    // Step 2: ek-ek front card wapas, back card lo
            sum -= cardPoints[k - i];     // front ka last card wapas
            sum += cardPoints[n - i];     // back ka agla card
            best = Math.max(best, sum);   // best update
        }

        return best;
    }
}

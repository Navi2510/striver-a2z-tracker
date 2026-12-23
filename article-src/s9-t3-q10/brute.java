import java.util.*;

class Solution {
    public int largestRectangleArea(int[] heights) {
        int best = 0;

        for (int i = 0; i < heights.length; i++) {   // Step 1: har start

            int mn = Integer.MAX_VALUE;   // Step 2: bars i..j ki min height
            for (int j = i; j < heights.length; j++) {
                mn = Math.min(mn, heights[j]);
                best = Math.max(best, mn * (j - i + 1));   // area = min × width
            }
        }

        return best;
    }
}

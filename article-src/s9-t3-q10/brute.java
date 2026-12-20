import java.util.*;

class Solution {
    public int largestRectangleArea(int[] heights) {
        int best = 0;
        for (int i = 0; i < heights.length; i++) {
            int mn = Integer.MAX_VALUE;
            for (int j = i; j < heights.length; j++) {     // bars i..j
                mn = Math.min(mn, heights[j]);
                best = Math.max(best, mn * (j - i + 1));
            }
        }
        return best;
    }
}

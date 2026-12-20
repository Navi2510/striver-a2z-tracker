import java.util.*;

class Solution {
    public int largestRectangleArea(int[] heights) {
        int n = heights.length, best = 0;
        Stack<Integer> st = new Stack<>();                 // increasing stack of indices
        for (int i = 0; i <= n; i++) {
            int h = (i == n) ? 0 : heights[i];             // height 0 at the end flushes the stack
            while (!st.isEmpty() && heights[st.peek()] >= h) {
                int height = heights[st.pop()];            // its right limit is i (next smaller)
                int left = st.isEmpty() ? -1 : st.peek();  // its left limit is the new top (prev smaller)
                best = Math.max(best, height * (i - left - 1));
            }
            st.push(i);
        }
        return best;
    }
}

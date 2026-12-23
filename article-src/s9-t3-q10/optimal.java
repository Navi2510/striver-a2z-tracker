import java.util.*;

class Solution {
    public int largestRectangleArea(int[] heights) {
        int n = heights.length, best = 0;
        Stack<Integer> st = new Stack<>();

        for (int i = 0; i <= n; i++) {           // Step 1: har bar (+ end pe height 0)
            int h = (i == n) ? 0 : heights[i];   // end pe 0 → sab pop

            while (!st.isEmpty() && heights[st.peek()] >= h) {    // Step 2: chhota bar aaya → bade bars pop karke unka area
                int height = heights[st.pop()];                   // popped bar: right limit = i
                int left = st.isEmpty() ? -1 : st.peek();         // left limit = naya top
                best = Math.max(best, height * (i - left - 1));   // area = height × (i - left - 1)
            }

            st.push(i);   // Step 3: index push
        }

        return best;
    }
}

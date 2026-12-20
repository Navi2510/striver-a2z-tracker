import java.util.*;

class Solution {
    public int largestRectangleArea(int[] heights) {
        int n = heights.length, best = 0;
        int[] pse = new int[n], nse = new int[n];
        Stack<Integer> st = new Stack<>();
        for (int i = 0; i < n; i++) {
            while (!st.isEmpty() && heights[st.peek()] >= heights[i]) st.pop();
            pse[i] = st.isEmpty() ? -1 : st.peek();        // nearest smaller on the left
            st.push(i);
        }
        st.clear();
        for (int i = n - 1; i >= 0; i--) {
            while (!st.isEmpty() && heights[st.peek()] >= heights[i]) st.pop();
            nse[i] = st.isEmpty() ? n : st.peek();         // nearest smaller on the right
            st.push(i);
        }
        for (int i = 0; i < n; i++) best = Math.max(best, heights[i] * (nse[i] - pse[i] - 1));
        return best;
    }
}

import java.util.*;

class Solution {
    public int largestRectangleArea(int[] heights) {
        int n = heights.length, best = 0;
        int[] pse = new int[n], nse = new int[n];
        Stack<Integer> st = new Stack<>();

        // Step 1: har bar ka previous smaller
        for (int i = 0; i < n; i++) {
            while (!st.isEmpty() && heights[st.peek()] >= heights[i]) st.pop();
            pse[i] = st.isEmpty() ? -1 : st.peek();   // left me pehla chhota
            st.push(i);
        }

        st.clear();

        for (int i = n - 1; i >= 0; i--) {   // Step 2: next smaller
            while (!st.isEmpty() && heights[st.peek()] >= heights[i]) st.pop();
            nse[i] = st.isEmpty() ? n : st.peek();   // right me pehla chhota
            st.push(i);
        }

        // Step 3: area = height × (nse - pse - 1)
        for (int i = 0; i < n; i++) best = Math.max(best, heights[i] * (nse[i] - pse[i] - 1));
        return best;
    }
}

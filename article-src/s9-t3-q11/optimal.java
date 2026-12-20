import java.util.*;

class Solution {
    private int largestRectangleArea(int[] heights) {
        int n = heights.length, best = 0;
        Stack<Integer> st = new Stack<>();
        for (int i = 0; i <= n; i++) {
            int h = (i == n) ? 0 : heights[i];
            while (!st.isEmpty() && heights[st.peek()] >= h) {
                int height = heights[st.pop()];
                int left = st.isEmpty() ? -1 : st.peek();
                best = Math.max(best, height * (i - left - 1));
            }
            st.push(i);
        }
        return best;
    }
    public int maximalRectangle(char[][] matrix) {
        if (matrix.length == 0) return 0;
        int m = matrix[0].length, best = 0;
        int[] heights = new int[m];                        // histogram of 1s ending at this row
        for (char[] row : matrix) {
            for (int j = 0; j < m; j++) heights[j] = (row[j] == '1') ? heights[j] + 1 : 0;
            best = Math.max(best, largestRectangleArea(heights));
        }
        return best;
    }
}

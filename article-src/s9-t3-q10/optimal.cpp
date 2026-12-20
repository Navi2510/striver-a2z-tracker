class Solution {
public:
    int largestRectangleArea(vector<int>& heights) {
        int n = heights.size(), best = 0;
        stack<int> st;                                     // increasing stack of indices
        for (int i = 0; i <= n; i++) {
            int h = (i == n) ? 0 : heights[i];             // height 0 at the end flushes the stack
            while (!st.empty() && heights[st.top()] >= h) {
                int height = heights[st.top()]; st.pop();  // its right limit is i (next smaller)
                int left = st.empty() ? -1 : st.top();     // its left limit is the new top (prev smaller)
                best = max(best, height * (i - left - 1));
            }
            st.push(i);
        }
        return best;
    }
};

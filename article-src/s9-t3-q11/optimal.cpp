class Solution {
public:
    int largestRectangleArea(vector<int>& heights) {
        int n = heights.size(), best = 0;
        stack<int> st;
        for (int i = 0; i <= n; i++) {
            int h = (i == n) ? 0 : heights[i];
            while (!st.empty() && heights[st.top()] >= h) {   // histogram: chhota bar aaya → pop karke area
                int height = heights[st.top()];
                st.pop();
                int left = st.empty() ? -1 : st.top();
                best = max(best, height * (i - left - 1));
            }

            st.push(i);
        }

        return best;
    }

    int maximalRectangle(vector<vector<char>>& matrix) {
        if (matrix.empty()) return 0;   // khaali matrix
        int m = matrix[0].size(), best = 0;
        vector<int> heights(m, 0);   // is row pe khatam hone wale 1s ka histogram
        for (auto& row : matrix) {
            // Step 1: 1 → height+1, 0 → reset
            for (int j = 0; j < m; j++) heights[j] = (row[j] == '1') ? heights[j] + 1 : 0;

            best = max(best, largestRectangleArea(heights));   // Step 2: is row ka histogram best
        }

        return best;
    }
};

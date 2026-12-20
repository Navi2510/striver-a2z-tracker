class Solution {
public:
    int largestRectangleArea(vector<int>& heights) {
        int n = heights.size(), best = 0;
        stack<int> st;
        for (int i = 0; i <= n; i++) {
            int h = (i == n) ? 0 : heights[i];
            while (!st.empty() && heights[st.top()] >= h) {
                int height = heights[st.top()]; st.pop();
                int left = st.empty() ? -1 : st.top();
                best = max(best, height * (i - left - 1));
            }
            st.push(i);
        }
        return best;
    }
    int maximalRectangle(vector<vector<char>>& matrix) {
        if (matrix.empty()) return 0;
        int m = matrix[0].size(), best = 0;
        vector<int> heights(m, 0);                         // histogram of 1s ending at this row
        for (auto& row : matrix) {
            for (int j = 0; j < m; j++) heights[j] = (row[j] == '1') ? heights[j] + 1 : 0;
            best = max(best, largestRectangleArea(heights));
        }
        return best;
    }
};

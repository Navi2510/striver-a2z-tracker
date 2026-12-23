class Solution {
public:
    int largestRectangleArea(vector<int>& heights) {
        int n = heights.size(), best = 0;
        vector<int> pse(n), nse(n);
        stack<int> st;

        // Step 1: har bar ka previous smaller
        for (int i = 0; i < n; i++) {
            while (!st.empty() && heights[st.top()] >= heights[i]) st.pop();
            pse[i] = st.empty() ? -1 : st.top();   // left me pehla chhota
            st.push(i);
        }
        while (!st.empty()) st.pop();

        for (int i = n - 1; i >= 0; i--) {   // Step 2: next smaller
            while (!st.empty() && heights[st.top()] >= heights[i]) st.pop();
            nse[i] = st.empty() ? n : st.top();   // right me pehla chhota
            st.push(i);
        }

        // Step 3: area = height × (nse - pse - 1)
        for (int i = 0; i < n; i++) best = max(best, heights[i] * (nse[i] - pse[i] - 1));
        return best;
    }
};

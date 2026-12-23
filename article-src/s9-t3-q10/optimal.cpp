class Solution {
public:
    int largestRectangleArea(vector<int>& heights) {
        int n = heights.size(), best = 0;
        stack<int> st;

        for (int i = 0; i <= n; i++) {           // Step 1: har bar (+ end pe height 0)
            int h = (i == n) ? 0 : heights[i];   // end pe 0 → sab pop

            while (!st.empty() && heights[st.top()] >= h) {   // Step 2: chhota bar aaya → bade bars pop karke unka area
                int height = heights[st.top()];               // popped bar: right limit = i
                st.pop();
                int left = st.empty() ? -1 : st.top();       // left limit = naya top
                best = max(best, height * (i - left - 1));   // area = height × (i - left - 1)
            }

            st.push(i);   // Step 3: index push
        }

        return best;
    }
};

class Solution {
public:
    vector<int> nextSmallerElement(vector<int>& arr) {
        int n = arr.size();
        vector<int> ans(n);
        stack<int> st;

        for (int i = n - 1; i >= 0; i--) {                        // Step 1: right se
            while (!st.empty() && st.top() >= arr[i]) st.pop();   // chhota nahi → bekaar → pop

            ans[i] = st.empty() ? -1 : st.top();   // Step 2: top = next smaller

            st.push(arr[i]);   // Step 3: candidate
        }

        return ans;
    }
};

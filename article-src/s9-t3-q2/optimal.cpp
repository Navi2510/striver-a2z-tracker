class Solution {
public:
    vector<int> nextGreaterElements(vector<int>& nums) {
        int n = nums.size();
        vector<int> ans(n);
        stack<int> st;
        for (int i = 2 * n - 1; i >= 0; i--) {            // pretend the array is written twice
            int x = nums[i % n];
            while (!st.empty() && st.top() <= x) st.pop();
            if (i < n) ans[i] = st.empty() ? -1 : st.top();   // answer only for the real copy
            st.push(x);
        }
        return ans;
    }
};

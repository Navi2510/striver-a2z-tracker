class Solution {
public:
    vector<int> nextGreaterElements(vector<int>& nums) {
        int n = nums.size();
        vector<int> ans(n);
        stack<int> st;

        for (int i = 2 * n - 1; i >= 0; i--) {               // Step 1: array do baar maano, right se
            int x = nums[i % n];                             // i % n = asli index
            while (!st.empty() && st.top() <= x) st.pop();   // jo chhote/equal hain wo kabhi NGE nahi banenge → pop

            if (i < n) ans[i] = st.empty() ? -1 : st.top();   // Step 2: sirf asli copy ka answer

            st.push(x);   // Step 3: candidate
        }

        return ans;
    }
};

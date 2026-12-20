class Solution {
public:
    vector<int> nextGreaterElement(vector<int>& nums1, vector<int>& nums2) {
        unordered_map<int, int> nge;
        stack<int> st;                                     // decreasing stack of values to the right
        for (int i = (int)nums2.size() - 1; i >= 0; i--) {
            while (!st.empty() && st.top() <= nums2[i]) st.pop();   // smaller ones can never be an NGE
            nge[nums2[i]] = st.empty() ? -1 : st.top();
            st.push(nums2[i]);
        }
        vector<int> ans;
        for (int x : nums1) ans.push_back(nge[x]);
        return ans;
    }
};

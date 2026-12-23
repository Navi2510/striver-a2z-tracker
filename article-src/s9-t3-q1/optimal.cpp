class Solution {
public:
    vector<int> nextGreaterElement(vector<int>& nums1, vector<int>& nums2) {
        unordered_map<int, int> nge;
        stack<int> st;

        for (int i = (int)nums2.size() - 1; i >= 0; i--) {          // Step 1: right se chalo
            while (!st.empty() && st.top() <= nums2[i]) st.pop();   // jo chhote/equal hain wo kabhi NGE nahi banenge → pop

            nge[nums2[i]] = st.empty() ? -1 : st.top();   // Step 2: top = next greater (khaali → -1)

            st.push(nums2[i]);   // Step 3: khud candidate
        }

        vector<int> ans;
        for (int x : nums1) ans.push_back(nge[x]);   // map se answers
        return ans;
    }
};

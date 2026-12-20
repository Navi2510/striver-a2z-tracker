class Solution {
public:
    vector<int> nextGreaterElement(vector<int>& nums1, vector<int>& nums2) {
        vector<int> ans(nums1.size());
        for (int i = 0; i < (int)nums1.size(); i++) {
            int j = 0;
            while (nums2[j] != nums1[i]) j++;              // find its position in nums2
            ans[i] = -1;
            for (int k = j + 1; k < (int)nums2.size(); k++)
                if (nums2[k] > nums1[i]) { ans[i] = nums2[k]; break; }   // first bigger to the right
        }
        return ans;
    }
};

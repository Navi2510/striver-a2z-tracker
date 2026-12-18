class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        int n = nums.size();
        set<vector<int>> st;
        for (int i = 0; i < n; i++) {
            set<int> seen;                                // values between i and j
            for (int j = i + 1; j < n; j++) {
                int third = -(nums[i] + nums[j]);
                if (seen.count(third)) {
                    vector<int> t = {nums[i], nums[j], third};
                    sort(t.begin(), t.end());
                    st.insert(t);
                }
                seen.insert(nums[j]);
            }
        }
        return vector<vector<int>>(st.begin(), st.end());
    }
};

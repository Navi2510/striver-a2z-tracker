class Solution {
public:
    vector<vector<int>> fourSum(vector<int>& nums, int target) {
        int n = nums.size();
        set<vector<int>> st;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                set<long long> seen;                     // values between j and k
                for (int k = j + 1; k < n; k++) {
                    long long fourth = (long long)target - nums[i] - nums[j] - nums[k];
                    if (seen.count(fourth)) {
                        vector<int> t = {nums[i], nums[j], nums[k], (int)fourth};
                        sort(t.begin(), t.end());
                        st.insert(t);
                    }
                    seen.insert(nums[k]);
                }
            }
        }
        return vector<vector<int>>(st.begin(), st.end());
    }
};

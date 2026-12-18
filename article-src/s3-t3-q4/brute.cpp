class Solution {
public:
    vector<vector<int>> fourSum(vector<int>& nums, int target) {
        int n = nums.size();
        set<vector<int>> st;
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                for (int k = j + 1; k < n; k++)
                    for (int l = k + 1; l < n; l++) {
                        long long sum = (long long)nums[i] + nums[j] + nums[k] + nums[l];   // can overflow int
                        if (sum == target) {
                            vector<int> t = {nums[i], nums[j], nums[k], nums[l]};
                            sort(t.begin(), t.end());
                            st.insert(t);
                        }
                    }
        return vector<vector<int>>(st.begin(), st.end());
    }
};

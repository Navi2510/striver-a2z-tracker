class Solution {
public:
    vector<vector<int>> fourSum(vector<int>& nums, int target) {
        int n = nums.size();
        set<vector<int>> st;

        for (int i = 0; i < n; i++)   // Step 1: har 4-tuple
            for (int j = i + 1; j < n; j++)
                for (int k = j + 1; k < n; k++)
                    for (int l = k + 1; l < n; l++) {
                        // long: 4 bade ints overflow kar sakte
                        long long sum = (long long)nums[i] + nums[j] + nums[k] + nums[l];

                        if (sum == target) {   // Step 2: mila → sorted karke set me
                            vector<int> t = {nums[i], nums[j], nums[k], nums[l]};
                            sort(t.begin(), t.end());
                            st.insert(t);
                        }
                    }
        return vector<vector<int>>(st.begin(), st.end());
    }
};

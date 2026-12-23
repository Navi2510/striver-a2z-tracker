class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        int n = nums.size();
        set<vector<int>> st;

        // Step 1: har triple (i, j, k)
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                for (int k = j + 1; k < n; k++) {
                    if (nums[i] + nums[j] + nums[k] == 0) {   // Step 2: sum 0 → sorted karke set me (duplicate hat jayenge)
                        vector<int> t = {nums[i], nums[j], nums[k]};
                        sort(t.begin(), t.end());
                        st.insert(t);
                    }
                }
            }
        }

        return vector<vector<int>>(st.begin(), st.end());
    }
};

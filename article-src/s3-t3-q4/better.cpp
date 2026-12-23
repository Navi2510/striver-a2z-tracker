class Solution {
public:
    vector<vector<int>> fourSum(vector<int>& nums, int target) {
        int n = nums.size();
        set<vector<int>> st;

        for (int i = 0; i < n; i++) {   // Step 1: pehle do fix
            for (int j = i + 1; j < n; j++) {
                set<long long> seen;   // j aur k ke beech ki values
                for (int k = j + 1; k < n; k++) {
                    // Step 2: chautha = target - teeno
                    long long fourth = (long long)target - nums[i] - nums[j] - nums[k];
                    if (seen.count(fourth)) {   // beech me mila → quadruplet
                        vector<int> t = {nums[i], nums[j], nums[k], (int)fourth};
                        sort(t.begin(), t.end());
                        st.insert(t);
                    }

                    seen.insert(nums[k]);   // k ko set me
                }
            }
        }

        return vector<vector<int>>(st.begin(), st.end());
    }
};

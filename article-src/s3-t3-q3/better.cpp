class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        int n = nums.size();
        set<vector<int>> st;

        for (int i = 0; i < n; i++) {   // Step 1: pehla element fix
            set<int> seen;              // i aur j ke beech ki values
            for (int j = i + 1; j < n; j++) {
                int third = -(nums[i] + nums[j]);   // Step 2: teesra = -(a + b)
                if (seen.count(third)) {            // beech me mila → triplet
                    vector<int> t = {nums[i], nums[j], third};
                    sort(t.begin(), t.end());
                    st.insert(t);
                }

                seen.insert(nums[j]);   // j ko set me daalo
            }
        }

        return vector<vector<int>>(st.begin(), st.end());
    }
};

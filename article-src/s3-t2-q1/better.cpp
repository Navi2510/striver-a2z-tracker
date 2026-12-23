class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> seen;   // value → index
        for (int i = 0; i < nums.size(); i++) {
            int need = target - nums[i];   // Step 1: partner chahiye: 9 - 7 = 2

            if (seen.count(need)) {   // Step 2: partner pehle dekha → answer
                return {seen[need], i};
            }

            seen[nums[i]] = i;   // Step 3: apni value save karo
        }

        return {-1, -1};
    }
};

class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> seen;                       // value -> index
        for (int i = 0; i < nums.size(); i++) {
            int need = target - nums[i];
            if (seen.count(need)) {                         // partner seen earlier
                return {seen[need], i};
            }
            seen[nums[i]] = i;
        }
        return {-1, -1};
    }
};

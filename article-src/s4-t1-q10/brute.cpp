class Solution {
public:
    int findMin(vector<int>& nums) {
        int mini = INT_MAX;   // Step 1: har value se min
        for (int v : nums) mini = min(mini, v);
        return mini;
    }
};

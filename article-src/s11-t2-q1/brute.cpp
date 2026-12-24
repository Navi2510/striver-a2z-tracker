class Solution {
public:
    int findKthLargest(vector<int> nums, int k) {
        sort(nums.begin(), nums.end());   // Step 1: sort

        return nums[nums.size() - k];   // Step 2: end se k-th
    }
};

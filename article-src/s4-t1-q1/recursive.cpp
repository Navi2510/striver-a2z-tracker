class Solution {
    int bs(vector<int>& nums, int low, int high, int target) {
        if (low > high) return -1;   // Step 1: base case: range khaali

        int mid = low + (high - low) / 2;      // Step 2: beech dekho
        if (nums[mid] == target) return mid;   // mila
        // chhota → right half me recursion
        if (nums[mid] < target) return bs(nums, mid + 1, high, target);
        return bs(nums, low, mid - 1, target);   // bada → left half me
    }

public:
    int search(vector<int>& nums, int target) {
        return bs(nums, 0, (int)nums.size() - 1, target);
    }
};

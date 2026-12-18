class Solution {
public:
    void nextPermutation(vector<int>& nums) {
        int n = nums.size(), ind = -1;
        for (int i = n - 2; i >= 0; i--) {                     // 1. find the break point
            if (nums[i] < nums[i + 1]) {
                ind = i;
                break;
            }
        }
        if (ind == -1) {                                       // last permutation: wrap around
            reverse(nums.begin(), nums.end());
            return;
        }
        for (int i = n - 1; i > ind; i--) {                    // 2. smallest element > nums[ind] on the right
            if (nums[i] > nums[ind]) {
                swap(nums[i], nums[ind]);
                break;
            }
        }
        reverse(nums.begin() + ind + 1, nums.end());           // 3. make the right part smallest
    }
};

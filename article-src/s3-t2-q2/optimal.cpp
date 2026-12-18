class Solution {
public:
    void sortColors(vector<int>& nums) {
        int low = 0, mid = 0, high = (int)nums.size() - 1;
        // [0..low-1] = 0s, [low..mid-1] = 1s, [mid..high] = unknown, [high+1..] = 2s
        while (mid <= high) {
            if (nums[mid] == 0) {
                swap(nums[low], nums[mid]);
                low++;
                mid++;
            } else if (nums[mid] == 1) {
                mid++;
            } else {
                swap(nums[mid], nums[high]);
                high--;                                     // don't move mid: new value unchecked
            }
        }
    }
};

class Solution {
public:
    int findMin(vector<int>& nums) {
        int low = 0, high = (int)nums.size() - 1, ans = INT_MAX;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (nums[low] <= nums[high]) {                    // whole range sorted: nums[low] is its min
                ans = min(ans, nums[low]);
                break;
            }
            if (nums[low] <= nums[mid]) {                     // left half sorted: its min is nums[low]
                ans = min(ans, nums[low]);
                low = mid + 1;                                // look in the unsorted right half
            } else {                                          // right half sorted: its min is nums[mid]
                ans = min(ans, nums[mid]);
                high = mid - 1;
            }
        }
        return ans;
    }
};

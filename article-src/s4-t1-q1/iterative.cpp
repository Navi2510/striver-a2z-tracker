class Solution {
public:
    int search(vector<int>& nums, int target) {
        int low = 0, high = (int)nums.size() - 1;
        while (low <= high) {                         // search space [low..high] not empty
            int mid = low + (high - low) / 2;          // overflow-safe middle
            if (nums[mid] == target) return mid;
            else if (nums[mid] < target) low = mid + 1;   // target is on the right
            else high = mid - 1;                      // target is on the left
        }
        return -1;
    }
};

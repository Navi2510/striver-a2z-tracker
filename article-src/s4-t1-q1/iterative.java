class Solution {
    public int search(int[] nums, int target) {
        int low = 0, high = nums.length - 1;
        while (low <= high) {                         // search space [low..high] not empty
            int mid = low + (high - low) / 2;          // overflow-safe middle
            if (nums[mid] == target) return mid;
            else if (nums[mid] < target) low = mid + 1;   // target is on the right
            else high = mid - 1;                      // target is on the left
        }
        return -1;
    }
}

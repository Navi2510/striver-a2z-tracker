class Solution {
    private int find(int[] nums, int target, boolean first) {
        int low = 0, high = nums.length - 1, ans = -1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (nums[mid] == target) {   // hit → index save
                ans = mid;
                if (first)
                    high = mid - 1;   // first chahiye → left me aur dhoondo
                else
                    low = mid + 1;   // last chahiye → right me aur
            } else if (nums[mid] < target)
                low = mid + 1;
            else
                high = mid - 1;
        }

        return ans;
    }

    public int[] searchRange(int[] nums, int target) {
        int first = find(nums, target, true);         // Step 1: pehla occurrence
        if (first == -1) return new int[] {-1, -1};   // nahi mila → [-1, -1]

        return new int[] {first, find(nums, target, false)};   // Step 2: last occurrence
    }
}

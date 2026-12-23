class Solution {
    public int findMin(int[] nums) {
        int low = 0, high = nums.length - 1, ans = Integer.MAX_VALUE;

        while (low <= high) {   // Step 1: binary search
            int mid = low + (high - low) / 2;

            if (nums[low] <= nums[high]) {   // Step 2: poori range sorted → pehla hi minimum → stop
                ans = Math.min(ans, nums[low]);
                break;
            }

            if (nums[low] <= nums[mid]) {   // Step 3: left half sorted → uska min nums[low] candidate
                ans = Math.min(ans, nums[low]);
                low = mid + 1;   // left half hatao, right me dhoondo
            } else {             // right half sorted → uska min nums[mid] candidate
                ans = Math.min(ans, nums[mid]);
                high = mid - 1;   // right half hatao
            }
        }

        return ans;
    }
}

class Solution {
public:
    int search(vector<int>& nums, int target) {
        int low = 0, high = (int)nums.size() - 1;

        while (low <= high) {   // Step 1: binary search
            int mid = low + (high - low) / 2;
            if (nums[mid] == target) return mid;   // mila

            if (nums[low] <= nums[mid]) {   // Step 2: left half sorted hai?
                // target sorted left half ki range me → left jao
                if (nums[low] <= target && target < nums[mid])
                    high = mid - 1;
                else
                    low = mid + 1;   // warna right
            } else {                 // right half sorted hai
                // target sorted right half me → right jao
                if (nums[mid] < target && target <= nums[high])
                    low = mid + 1;
                else
                    high = mid - 1;   // warna left
            }
        }

        return -1;
    }
};

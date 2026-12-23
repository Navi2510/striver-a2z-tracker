class Solution {
public:
    int findPeakElement(vector<int>& nums) {
        int n = nums.size();
        if (n == 1) return 0;

        if (nums[0] > nums[1]) return 0;   // Step 1: edges pehle
        if (nums[n - 1] > nums[n - 2]) return n - 1;

        int low = 1, high = n - 2;   // Step 2: beech me binary search
        while (low <= high) {
            int mid = low + (high - low) / 2;
            // dono se bada → peak
            if (nums[mid] > nums[mid - 1] && nums[mid] > nums[mid + 1]) return mid;
            if (nums[mid] > nums[mid - 1])
                low = mid + 1;   // chadhai → peak right me pakka
            else
                high = mid - 1;   // utaar/valley → peak left me
        }

        return -1;
    }
};

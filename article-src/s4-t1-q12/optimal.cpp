class Solution {
public:
    int singleNonDuplicate(vector<int>& nums) {
        int n = nums.size();
        if (n == 1) return nums[0];

        if (nums[0] != nums[1]) return nums[0];   // Step 1: edges pehle
        if (nums[n - 1] != nums[n - 2]) return nums[n - 1];

        int low = 1, high = n - 2;   // Step 2: beech me binary search
        while (low <= high) {
            int mid = low + (high - low) / 2;
            // dono se alag → mila
            if (nums[mid] != nums[mid - 1] && nums[mid] != nums[mid + 1]) return nums[mid];
            // single se pehle: pair even index se shuru (odd mid = left ke equal, even mid = right ke equal)
            if ((mid % 2 == 1 && nums[mid] == nums[mid - 1]) || (mid % 2 == 0 && nums[mid] == nums[mid + 1])) {
                low = mid + 1;   // left side pe hain → right jao
            } else {
                high = mid - 1;   // pattern toota → right side pe → left jao
            }
        }

        return -1;
    }
};

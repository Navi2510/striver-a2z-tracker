class Solution {
public:
    int singleNonDuplicate(vector<int>& nums) {
        int n = nums.size();
        if (n == 1) return nums[0];   // ek hi element
        for (int i = 0; i < n; i++) {
            if (i == 0) {
                if (nums[0] != nums[1]) return nums[0];

            }   // Step 1: pehla: sirf right se compare
            // last: sirf left se
            else if (i == n - 1) {
                if (nums[i] != nums[i - 1]) return nums[i];
            }

            // Step 2: dono neighbours se alag → single
            else if (nums[i] != nums[i - 1] && nums[i] != nums[i + 1])
                return nums[i];
        }

        return -1;
    }
};

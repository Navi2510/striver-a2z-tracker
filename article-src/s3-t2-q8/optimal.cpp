class Solution {
public:
    void nextPermutation(vector<int>& nums) {
        int n = nums.size(), ind = -1;

        for (int i = n - 2; i >= 0; i--) {   // Step 1: right se pehla dip dhoondo (3 < 5 → index 1)
            if (nums[i] < nums[i + 1]) {     // break point mila
                ind = i;
                break;
            }
        }

        if (ind == -1) {   // koi dip nahi → last permutation → poora reverse
            reverse(nums.begin(), nums.end());
            return;
        }

        for (int i = n - 1; i > ind; i--) {   // Step 2: right me nums[ind] se bada sabse chhota (4)
            if (nums[i] > nums[ind]) {
                swap(nums[i], nums[ind]);   // swap: [1,4,5,3,2]
                break;
            }
        }

        reverse(nums.begin() + ind + 1, nums.end());   // Step 3: tail reverse → sabse chhota: [1,4,2,3,5]
    }
};

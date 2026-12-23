class Solution {
public:
    void moveZeroes(vector<int>& nums) {
        int n = nums.size();

        int j = -1;   // Step 1: pehla zero dhoondo
        for (int i = 0; i < n; i++) {
            if (nums[i] == 0) {
                j = i;
                break;
            }
        }

        if (j == -1) return;   // koi zero nahi → kuch nahi karna

        for (int i = j + 1; i < n; i++) {   // Step 2: zero ke baad scan
            if (nums[i] != 0) {             // non-zero mila
                swap(nums[i], nums[j]);     // zero ki jagah swap: [1,0,0,3,12]

                j++;   // Step 3: agla zero ab j+1 pe
            }
        }
    }
};

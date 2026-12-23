class Solution {
public:
    void sortColors(vector<int>& nums) {
        int c0 = 0, c1 = 0, c2 = 0;   // Step 1: teeno ka count
        for (int x : nums) {
            if (x == 0)
                c0++;
            else if (x == 1)
                c1++;
            else
                c2++;
        }

        int k = 0;   // Step 2: order me overwrite: pehle 0s
        for (int i = 0; i < c0; i++) nums[k++] = 0;
        for (int i = 0; i < c1; i++) nums[k++] = 1;   // phir 1s
        for (int i = 0; i < c2; i++) nums[k++] = 2;   // phir 2s
    }
};

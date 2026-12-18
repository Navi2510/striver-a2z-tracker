class Solution {
public:
    void sortColors(vector<int>& nums) {
        int c0 = 0, c1 = 0, c2 = 0;
        for (int x : nums) {                                // count each colour
            if (x == 0) c0++;
            else if (x == 1) c1++;
            else c2++;
        }
        int k = 0;
        for (int i = 0; i < c0; i++) nums[k++] = 0;         // overwrite in order
        for (int i = 0; i < c1; i++) nums[k++] = 1;
        for (int i = 0; i < c2; i++) nums[k++] = 2;
    }
};

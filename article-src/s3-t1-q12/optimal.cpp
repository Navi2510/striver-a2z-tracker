class Solution {
public:
    int singleNumber(vector<int>& nums) {
        int xr = 0;
        for (int x : nums) {
            xr ^= x;                      // pairs cancel: a ^ a = 0
        }
        return xr;                        // only the single one is left
    }
};

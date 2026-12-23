class Solution {
public:
    int singleNumber(vector<int>& nums) {
        int xr = 0;   // Step 1: 0 se shuru
        for (int x : nums) {
            xr ^= x;   // Step 2: sab XOR: pairs cancel (a^a = 0)
        }

        return xr;   // Step 3: akela bacha
    }
};

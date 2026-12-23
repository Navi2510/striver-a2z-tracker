class Solution {
public:
    vector<int> rearrangeArray(vector<int>& nums) {
        int n = nums.size();
        vector<int> ans(n);

        int posIndex = 0, negIndex = 1;   // Step 1: agla khaali even / odd slot
        for (int x : nums) {
            if (x > 0) {   // Step 2: positive → even slot
                ans[posIndex] = x;
                posIndex += 2;   // agla even
            } else {
                ans[negIndex] = x;
                negIndex += 2;   // negative → odd slot, agla odd
            }
        }

        return ans;
    }
};

class Solution {
public:
    void moveZeroes(vector<int>& nums) {
        int n = nums.size();
        vector<int> temp;
        for (int x : nums) {
            if (x != 0) temp.push_back(x);   // 1. collect non-zeros in order
        }
        for (int i = 0; i < temp.size(); i++) {
            nums[i] = temp[i];               // 2. write them at the front
        }
        for (int i = temp.size(); i < n; i++) {
            nums[i] = 0;                     // 3. fill the rest with zeros
        }
    }
};

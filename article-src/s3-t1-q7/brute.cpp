class Solution {
public:
    void moveZeroes(vector<int>& nums) {
        int n = nums.size();
        vector<int> temp;
        for (int x : nums) {
            if (x != 0) temp.push_back(x);   // Step 1: non-zeros order me collect
        }

        for (int i = 0; i < temp.size(); i++) {
            nums[i] = temp[i];   // Step 2: front me likho
        }

        for (int i = temp.size(); i < n; i++) {
            nums[i] = 0;   // Step 3: baaki zero
        }
    }
};

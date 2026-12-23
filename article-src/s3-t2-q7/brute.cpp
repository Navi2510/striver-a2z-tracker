class Solution {
public:
    vector<int> rearrangeArray(vector<int>& nums) {
        vector<int> pos, neg;
        for (int x : nums) {
            if (x > 0)

                pos.push_back(x);   // Step 1: positives aur negatives alag lists me
            else
                neg.push_back(x);
        }

        for (int i = 0; i < (int)nums.size() / 2; i++) {
            nums[2 * i] = pos[i];       // Step 2: even index pe positive
            nums[2 * i + 1] = neg[i];   // odd index pe negative
        }

        return nums;
    }
};

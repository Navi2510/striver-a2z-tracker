class Solution {
public:
    vector<int> searchRange(vector<int>& nums, int target) {
        int first = -1, last = -1;

        for (int i = 0; i < nums.size(); i++) {   // Step 1: scan
            if (nums[i] == target) {
                if (first == -1) first = i;   // pehli baar mila
                last = i;                     // har baar latest index
            }
        }

        return {first, last};
    }
};

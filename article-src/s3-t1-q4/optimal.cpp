class Solution {
public:
    int removeDuplicates(vector<int>& nums) {
        if (nums.empty()) return 0;
        int i = 0;                        // last position of the unique part
        for (int j = 1; j < nums.size(); j++) {
            if (nums[j] != nums[i]) {     // new value found
                i++;
                nums[i] = nums[j];        // extend the unique part
            }
        }
        return i + 1;                     // count of unique elements
    }
};

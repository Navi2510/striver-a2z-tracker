class Solution {
public:
    bool search(vector<int>& nums, int target) {
        for (int v : nums)
            if (v == target) return true;   // linear search
        return false;
    }
};

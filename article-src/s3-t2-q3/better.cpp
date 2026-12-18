class Solution {
public:
    int majorityElement(vector<int>& nums) {
        unordered_map<int, int> freq;
        for (int x : nums) {
            if (++freq[x] > (int)nums.size() / 2) return x; // crossed n/2
        }
        return -1;
    }
};

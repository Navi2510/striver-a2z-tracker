class Solution {
public:
    int majorityElement(vector<int>& nums) {
        unordered_map<int, int> freq;
        for (int x : nums) {
            if (++freq[x] > (int)nums.size() / 2) return x;   // Step 1: count badhao | Step 2: n/2 cross → answer
        }

        return -1;
    }
};

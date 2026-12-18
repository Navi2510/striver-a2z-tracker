class Solution {
public:
    vector<int> majorityElement(vector<int>& nums) {
        int n = nums.size(), mini = n / 3 + 1;           // a count of exactly mini crosses n/3
        unordered_map<int, int> freq;
        vector<int> ls;
        for (int x : nums) {
            if (++freq[x] == mini) ls.push_back(x);       // add exactly once
            if (ls.size() == 2) break;
        }
        sort(ls.begin(), ls.end());
        return ls;
    }
};

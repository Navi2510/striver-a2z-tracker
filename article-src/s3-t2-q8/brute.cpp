class Solution {
    void gen(vector<int>& a, vector<bool>& used, vector<int>& cur, set<vector<int>>& all) {
        if (cur.size() == a.size()) {
            all.insert(cur);
            return;
        }
        for (int i = 0; i < a.size(); i++) {
            if (used[i]) continue;
            used[i] = true;
            cur.push_back(a[i]);
            gen(a, used, cur, all);
            cur.pop_back();
            used[i] = false;
        }
    }
public:
    void nextPermutation(vector<int>& nums) {
        set<vector<int>> all;                                  // every permutation, sorted, no duplicates
        vector<bool> used(nums.size(), false);
        vector<int> cur;
        gen(nums, used, cur, all);
        auto it = all.upper_bound(nums);                       // the one right after the current
        nums = (it == all.end()) ? *all.begin() : *it;         // last one wraps to the first
    }
};

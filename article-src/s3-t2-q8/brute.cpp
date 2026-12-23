class Solution {
    void gen(vector<int>& a, vector<bool>& used, vector<int>& cur, set<vector<int>>& all) {
        if (cur.size() == a.size()) {   // saare permutations banao (recursion)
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
        set<vector<int>> all;
        vector<bool> used(nums.size(), false);
        vector<int> cur;
        gen(nums, used, cur, all);

        auto it = all.upper_bound(nums);                 // Step 2: current ke baad wala
        nums = (it == all.end()) ? *all.begin() : *it;   // last tha → pehle pe wrap
    }
};

class Solution {
public:
    vector<int> topKFrequent(vector<int> nums, int k) {
        unordered_map<int, int> cnt;

        for (int x : nums) cnt[x]++;                   // Step 1: count
        vector<vector<int>> bucket(nums.size() + 1);   // bucket[f] = jo values f baar aayi

        for (auto& [v, c] : cnt) bucket[c].push_back(v);   // Step 2: value ko uski frequency wale bucket me
        vector<int> ans;

        for (int f = nums.size(); f >= 1 && (int)ans.size() < k; f--)   // Step 3: badi frequency se neeche
            for (int v : bucket[f])
                if ((int)ans.size() < k) ans.push_back(v);
        return ans;
    }
};
